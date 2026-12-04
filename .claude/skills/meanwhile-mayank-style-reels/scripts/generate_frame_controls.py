#!/usr/bin/env python3
"""Expand authored generic scene and motion-track CSVs to one row per frame.

This is a timing/interpolation utility, NOT an automatic script-to-scenes AI,
video renderer, source-reference tracker, rig generator or animation-quality test.
Blank output cells mean no authored value at that frame, never an implicit hold.
"""
import argparse
import csv
import math
import re
import sys
from pathlib import Path

SCENE_COLS={'scene_id','start_frame','end_frame_exclusive'}
TRACK_COLS={'scene_id','track_id','layer_type','property','start_frame','end_frame_exclusive','start_value','end_value','easing','unit'}
RESERVED={'frame','time_s','scene_id'}
TRACK_NAME=re.compile(r'^[A-Za-z][A-Za-z0-9_.:-]*$')
EASING={'hold','linear','smoothstep','ease_out_cubic'}

def read_rows(path,required):
 with path.open('r',encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f)
  if not reader.fieldnames:raise ValueError(f'{path}: missing header')
  if len(reader.fieldnames)!=len(set(reader.fieldnames)):raise ValueError(f'{path}: duplicate column names')
  missing=required-set(reader.fieldnames)
  if missing:raise ValueError(f'{path}: missing columns: {", ".join(sorted(missing))}')
  out=[]
  for line,row in enumerate(reader,2):
   if None in row:raise ValueError(f'{path}: extra values on line {line}')
   if all(not (v or '').strip() for v in row.values()):continue
   out.append((line,{k:(v or '').strip() for k,v in row.items()}))
  return out

def integer(text,where):
 try:
  n=float(text)
  if not math.isfinite(n) or n!=int(n):raise ValueError
  return int(n)
 except (ValueError,OverflowError):raise ValueError(f'{where}: expected a whole frame number, got {text!r}')

def number(text,where):
 try:x=float(text)
 except ValueError:raise ValueError(f'{where}: expected a number, got {text!r}')
 if not math.isfinite(x):raise ValueError(f'{where}: value must be finite')
 return x

def load_scenes(path,fps,max_frames):
 rows=read_rows(path,SCENE_COLS)
 if not rows:raise ValueError('No scene rows. Populate the scene template first.')
 scenes=[];by_id={};expected=0
 for line,r in rows:
  where=f'{path}:{line}';sid=r['scene_id']
  if not sid:raise ValueError(f'{where}: scene_id is empty')
  if sid in by_id:raise ValueError(f'{where}: duplicate scene_id {sid}')
  a=integer(r['start_frame'],where);b=integer(r['end_frame_exclusive'],where)
  if r.get('fps') and integer(r['fps'],f'{where} fps')!=fps:
   raise ValueError(f'{where}: declared fps={r["fps"]} does not match --fps {fps}')
  if a!=expected:raise ValueError(f'{where}: expected scene start {expected}, got {a}; scene assignments must be contiguous and in time order')
  if b<=a:raise ValueError(f'{where}: end_frame_exclusive must be greater than start_frame')
  if b>max_frames:raise ValueError(f'{where}: total exceeds --max-frames ({max_frames})')
  for column,frame in [('start_s',a),('end_s',b)]:
   if r.get(column):
    seconds=number(r[column],f'{where} {column}')
    if abs(seconds-frame/fps)>(.5/fps+1e-9):
     raise ValueError(f'{where}: {column}={seconds} does not agree with frame {frame} at {fps} fps')
  s={'id':sid,'start':a,'end':b};scenes.append(s);by_id[sid]=s;expected=b
 return scenes,by_id

def load_tracks(path,scenes):
 rows=read_rows(path,TRACK_COLS);tracks={};meta={}
 for line,r in rows:
  where=f'{path}:{line}';sid=r['scene_id'];name=r['track_id'];layer=r['layer_type'];prop=r['property'];unit=r['unit']
  if sid not in scenes:raise ValueError(f'{where}: unknown scene_id {sid!r}')
  if not TRACK_NAME.fullmatch(name) or name in RESERVED:
   raise ValueError(f'{where}: track_id must be a non-reserved ASCII identifier, e.g. camera.scale')
  if not layer or not prop or not unit:raise ValueError(f'{where}: layer_type, property and unit must not be empty')
  descriptor=(layer,prop,unit)
  if name in meta and meta[name]!=descriptor:raise ValueError(f'{where}: track_id {name} changed layer/property/unit')
  meta[name]=descriptor
  a=integer(r['start_frame'],where);b=integer(r['end_frame_exclusive'],where)
  scene=scenes[sid]
  if a<scene['start'] or b>scene['end'] or b<=a:
   raise ValueError(f'{where}: track interval [{a},{b}) must fit in scene {sid} [{scene["start"]},{scene["end"]})')
  v0=number(r['start_value'],where);v1=number(r['end_value'],where);ease=r['easing'].lower()
  if ease not in EASING:raise ValueError(f'{where}: unsupported easing {ease!r}; use {", ".join(sorted(EASING))}')
  if (ease=='hold' or b-a==1) and abs(v0-v1)>1e-12:
   raise ValueError(f'{where}: a hold or one-frame segment needs equal start/end values')
  tracks.setdefault(name,[]).append({'scene_id':sid,'start':a,'end':b,'a':v0,'b':v1,'easing':ease})
 for name,segments in tracks.items():
  segments.sort(key=lambda s:s['start'])
  for left,right in zip(segments,segments[1:]):
   if right['start']<left['end']:raise ValueError(f'track {name}: overlapping segments at frame {right["start"]}')
 return tracks

def value(s,frame):
 count=s['end']-s['start']
 u=0. if count==1 else (frame-s['start'])/(count-1)
 if s['easing']=='hold':p=0.
 elif s['easing']=='linear':p=u
 elif s['easing']=='smoothstep':p=u*u*(3-2*u)
 else:p=1-(1-u)**3
 return s['a']+(s['b']-s['a'])*p

def run():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--scenes',type=Path,required=True);a.add_argument('--tracks',type=Path,required=True)
 a.add_argument('--fps',type=int,required=True,help='Integer fps, e.g. 24, 25, 30 or 60')
 a.add_argument('--output',type=Path,required=True);a.add_argument('--max-frames',type=int,default=1000000)
 p=a.parse_args()
 if not 1<=p.fps<=240:raise ValueError('fps must be an integer from 1 to 240')
 if p.max_frames<1:raise ValueError('max-frames must be positive')
 if p.output.exists():raise ValueError(f'Refusing to overwrite {p.output}')
 scenes,scene_map=load_scenes(p.scenes,p.fps,p.max_frames);tracks=load_tracks(p.tracks,scene_map)
 names=sorted(tracks);p.output.parent.mkdir(parents=True,exist_ok=True)
 heads=['frame','time_s','scene_id']+names;positions={name:0 for name in names};j=0
 with p.output.open('x',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=heads);w.writeheader()
  for frame in range(scenes[-1]['end']):
   while frame>=scenes[j]['end']:j+=1
   row={'frame':frame,'time_s':f'{frame/p.fps:.6f}','scene_id':scenes[j]['id']}
   for name in names:
    segments=tracks[name];idx=positions[name]
    while idx<len(segments) and frame>=segments[idx]['end']:idx+=1
    positions[name]=idx
    if idx<len(segments) and segments[idx]['start']<=frame<segments[idx]['end']:
     row[name]=f'{value(segments[idx],frame):.6f}'
   w.writerow(row)
 print(f'Wrote {scenes[-1]["end"]} frames ({scenes[-1]["end"]/p.fps:.3f} s at {p.fps} fps), {len(scenes)} scenes and {len(names)} authored tracks to {p.output}.')
 if not names:print('WARNING: no motion tracks were authored; output contains frame timing only.')
 print('Blank track cells = undefined, not an automatic hold. A renderer-specific mapping is still needed.')

if __name__=='__main__':
 try:run()
 except (ValueError,OSError,csv.Error) as e:print('ERROR:',e,file=sys.stderr);sys.exit(2)
