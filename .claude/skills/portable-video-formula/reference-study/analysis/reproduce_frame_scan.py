#!/usr/bin/env python3
"""Decode each source frame; save per-frame screen-motion proxies and 1-Hz stills.
Screen coordinates are computed on a 160x284 image. This is not a solved 3D camera path.
"""
import os,cv2,csv,json,math,sys,time,statistics
import numpy as np
from pathlib import Path
cv2.setNumThreads(2)
if len(sys.argv)<4: raise SystemExit('usage: analyze_frames.py VIDEO LABEL OUTPUT [MAX_SECONDS]')
video,label,out=sys.argv[1:4];out=Path(out);out.mkdir(parents=True,exist_ok=True)
limit=float(sys.argv[4]) if len(sys.argv)>4 else float('inf')
frames_dir=out/'frames'/label;frames_dir.mkdir(parents=True,exist_ok=True)
cap=cv2.VideoCapture(video)
if not cap.isOpened(): raise RuntimeError('Cannot open: '+video)
fps=cap.get(cv2.CAP_PROP_FPS);expected=int(cap.get(cv2.CAP_PROP_FRAME_COUNT));W=160;H=284
mask=np.zeros((H,W),dtype=np.uint8);mask[int(H*.26):int(H*.88),int(W*.04):int(W*.96)]=255
fields=['frame','time_s','mean_luma','diff_mad','frac_diff_gt5','hist_delta','exact_repeat_downscaled','tracked','inlier_fraction','center_dx_pct_w','center_dy_pct_h','scale_pct','rotation_deg','median_flow_px','fit_resid_px']
outfile=out/f'{label}-all-frame-metrics.csv';summary=[];i=0;prev=None;histprev=None;seconds_saved=set();t0=time.time()
with outfile.open('w',newline='') as f:
 writer=csv.writer(f);writer.writerow(fields)
 while True:
  ok,img=cap.read()
  if not ok:break
  t=i/fps
  if t>=limit: break
  small=cv2.resize(img,(W,H),interpolation=cv2.INTER_AREA);grey=cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)
  hist=cv2.calcHist([grey],[0],None,[32],[0,256]);hist=hist/(W*H);lum=float(grey.mean())
  mad=frac=hd=repeat=None;tracked=0;infrac=dx=dy=sc=ang=flow=fit=None
  if prev is not None:
   diff=cv2.absdiff(grey,prev);mad=float(diff.mean());frac=float((diff>5).mean());repeat=int(not np.any(diff));hd=float(np.abs(hist-histprev).sum()/2)
   points=cv2.goodFeaturesToTrack(prev,maxCorners=80,qualityLevel=.015,minDistance=5,mask=mask,blockSize=5)
   if points is not None and len(points)>=6:
    new,st,err=cv2.calcOpticalFlowPyrLK(prev,grey,points,None,winSize=(15,15),maxLevel=2,criteria=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,16,.02))
    if new is not None and st is not None:
     p=points[st.ravel()==1].reshape(-1,2);q=new[st.ravel()==1].reshape(-1,2);tracked=len(p)
     if tracked>=6:
      flow=float(np.median(np.linalg.norm(q-p,axis=1)))
      M,inliers=cv2.estimateAffinePartial2D(p,q,method=cv2.RANSAC,ransacReprojThreshold=1.5,maxIters=100,confidence=.95,refineIters=3)
      if M is not None and inliers is not None:
       ix=inliers.ravel().astype(bool);infrac=float(ix.mean());a,b=M[0,0],M[1,0];sc=(math.hypot(a,b)-1)*100;ang=math.degrees(math.atan2(b,a)); center=np.array([W/2,H/2,1.]);m=M@center;dx=(float(m[0])-W/2)/W*100;dy=(float(m[1])-H/2)/H*100
       if np.any(ix):fit=float(np.median(np.linalg.norm((p[ix]@M[:,:2].T+M[:,2])-q[ix],axis=1)))
  fmt=lambda v,n=4: '' if v is None else f'{v:.{n}f}'
  writer.writerow([i,fmt(t,4),fmt(lum,2),fmt(mad,3),fmt(frac,4),fmt(hd,4),'' if repeat is None else repeat,tracked,fmt(infrac,3),fmt(dx,4),fmt(dy,4),fmt(sc,4),fmt(ang,4),fmt(flow,3),fmt(fit,3)])
  sec=int(t)
  # First frame at or after the midpoint of each whole second, when it exists.
  if sec not in seconds_saved and t>=sec+.5-1e-6:
   shot=cv2.resize(img,(360,640),interpolation=cv2.INTER_AREA);cv2.imwrite(str(frames_dir/f'{sec:03d}.jpg'),shot,[int(cv2.IMWRITE_JPEG_QUALITY),86]);seconds_saved.add(sec)
  if mad is not None:summary.append((mad,frac,hd,repeat,infrac,dx,dy,sc,ang,flow))
  prev=grey;histprev=hist;i+=1
  if i%600==0: print(label,'frame',i,'time',round(t,1),'speed',round(i/(time.time()-t0),1),'fps',flush=True)
cap.release(); elapsed=time.time()-t0
meta={'label':label,'source':video,'fps':fps,'reported_frames':expected,'decoded_frames':i,'covered_seconds':round(i/fps,5),'analysis_resolution':[W,H],'feature_region':'x=4–96%, y=26–88% of frame','seconds_sampled':len(seconds_saved),'elapsed_seconds':round(elapsed,1),'processing_frames_per_second':round(i/elapsed,2),'note':'All decoded frames receive a metric row; 1-Hz stills are samples. Flow is a 2D screen-space proxy; text, object movement, compression, blur, occlusion, transitions and 3D parallax can invalidate it. Transform is not proof of actual camera, app or model.'}
(out/f'{label}-scan-summary.json').write_text(json.dumps(meta,indent=2));print('SCAN_DONE',json.dumps(meta),flush=True)
