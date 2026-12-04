#!/usr/bin/env python3
"""Create sampled labeled motion strip from a local video. Not continuous playback."""
import argparse
import math
from pathlib import Path
import cv2
from PIL import Image, ImageDraw

p = argparse.ArgumentParser()
p.add_argument('video')
p.add_argument('output')
p.add_argument('--start', type=float, required=True, help='seconds relative to first decoded frame')
p.add_argument('--end', type=float, required=True, help='last sample upper bound, seconds')
p.add_argument('--step-frames', type=int, required=True)
p.add_argument('--columns', type=int, default=6)
a = p.parse_args()
if a.start < 0 or a.end <= a.start or a.step_frames < 1 or a.columns < 1:
    p.error('require 0 <= start < end and positive step/columns')
cap = cv2.VideoCapture(a.video)
if not cap.isOpened():
    raise SystemExit('Cannot open input video')
fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    raise SystemExit('Unknown nominal fps')
first, last = int(a.start * fps), int(a.end * fps)
cap.set(cv2.CAP_PROP_POS_FRAMES, first)
frames = []
for i in range(first, last + 1):
    ok, frame = cap.read()
    if not ok:
        break
    if (i - first) % a.step_frames:
        continue
    frame = cv2.resize(frame, (180, 320), interpolation=cv2.INTER_AREA)
    frames.append((i, Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))))
cap.release()
if not frames:
    raise SystemExit('No frames decoded')
cell_w, cell_h = 180, 344
sheet = Image.new('RGB', (a.columns * cell_w, math.ceil(len(frames) / a.columns) * cell_h), '#121a22')
draw = ImageDraw.Draw(sheet)
for n, (i, image) in enumerate(frames):
    x, y = (n % a.columns) * cell_w, (n // a.columns) * cell_h
    draw.text((x + 4, y + 4), f'{i/fps:.3f}s  frame {i}', fill='white')
    sheet.paste(image, (x, y + 24))
output = Path(a.output)
output.parent.mkdir(parents=True, exist_ok=True)
sheet.save(output, quality=80, optimize=True)
print(f'{len(frames)} sampled images; nominal fps={fps:g}; output={output}')
