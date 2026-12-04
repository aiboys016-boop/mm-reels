#!/usr/bin/env python3
"""
Initialize a new Advanced Explainer Reel project (Meanwhile Mayank + Portable Video Formula).
Creates the project scaffold with:
- HyperFrames GSAP code canvas starter (index.html, camera rig, notebook overlay, SFX kit)
- 6-Sheet Planning Framework (00-project-brief, 01-scene-plan, 02-second-map, 03-motion-tracks, 04-image-assets, 05-audio-plan, 06-qa)
- Authoritative documentation (BEAT_SHEET.md, SCRIPT.md, IMAGES_NEEDED.md, PROGRESS.md)
"""

import sys
import os
import shutil
import re

def init_advanced_reel(target_dir, duration=10.0):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    skill_root = os.path.dirname(script_dir)
    starter_dir = os.path.join(skill_root, "templates", "starter")
    sheets_dir = os.path.join(skill_root, "templates", "sheets")
    
    if os.path.exists(os.path.join(target_dir, "index.html")):
        print(f"Error: {target_dir}/index.html already exists. Choose a new version folder (e.g. _v2).")
        sys.exit(1)
        
    os.makedirs(os.path.join(target_dir, "assets", "images_in"), exist_ok=True)
    os.makedirs(os.path.join(target_dir, "assets", "audio"), exist_ok=True)
    os.makedirs(os.path.join(target_dir, "assets", "img"), exist_ok=True)
    os.makedirs(os.path.join(target_dir, "transcript"), exist_ok=True)
    os.makedirs(os.path.join(target_dir, "sheets"), exist_ok=True)
    
    # Copy starter files
    if os.path.exists(starter_dir):
        for item in os.listdir(starter_dir):
            s = os.path.join(starter_dir, item)
            d = os.path.join(target_dir, item)
            if os.path.isdir(s):
                shutil.copytree(s, d, dirs_exist_ok=True)
            else:
                shutil.copy2(s, d)
                
    # Copy Markdown templates
    template_files = [
        "BEAT_SHEET_TEMPLATE.md",
        "IMAGES_NEEDED_TEMPLATE.md",
        "SCRIPT_TEMPLATE.md",
        "PROGRESS_TEMPLATE.md"
    ]
    for tf in template_files:
        src = os.path.join(skill_root, "templates", tf)
        dst = os.path.join(target_dir, tf.replace("_TEMPLATE", ""))
        if os.path.exists(src):
            shutil.copy2(src, dst)
            
    # Copy Portable Formula Sheets into sheets/
    if os.path.exists(sheets_dir):
        for item in os.listdir(sheets_dir):
            s = os.path.join(sheets_dir, item)
            d = os.path.join(target_dir, "sheets", item)
            shutil.copy2(s, d)
            
    # Update duration in index.html
    html_path = os.path.join(target_dir, "index.html")
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            content = f.read()
        content = re.sub(r'data-duration="[^"]*"', f'data-duration="{duration}"', content)
        content = re.sub(r'const END = [^;]*;', f'const END = {duration};', content)
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(content)
            
    print(f"[OK] Advanced Reel initialized at: {target_dir} ({duration}s)")
    print(f"[OK] Sheets generated in: {os.path.join(target_dir, 'sheets')}")
    print(f"Next steps:")
    print(f" 1. Add voice-over to {target_dir}/assets/audio/voiceover.mp3")
    print(f" 2. Run transcribe to produce transcript/words.tsv")
    print(f" 3. Fill sheets/01-scene-plan.csv & BEAT_SHEET.md with anti-slop 5-track motion")
    print(f" 4. Build code canvas in index.html and verify with qc_motion.py")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python init_advanced_reel.py <TARGET_DIR> [DURATION_SECONDS]")
        sys.exit(1)
    target = sys.argv[1]
    dur = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
    init_advanced_reel(target, dur)
