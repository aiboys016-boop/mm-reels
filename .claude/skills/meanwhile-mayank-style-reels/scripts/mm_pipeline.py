#!/usr/bin/env python3
"""
Meanwhile Mayank (MM) + Portable Video Formula Unified Reel Pipeline.
Uses:
- .claude/skills/meanwhile-mayank-style-reels/SKILL.md
- .claude/skills/meanwhile-mayank-style-reels/guides/01-IMAGE-STYLE.md .. 04-VOICE-AND-QA.md
- .claude/skills/portable-video-formula/reference-study/03-REUSABLE-PLAYBOOK.md
"""

import argparse
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Optional, Tuple

SCRIPTS_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPTS_DIR.parent
ROOT_DIR = SKILL_DIR.parent.parent.parent
PROJECTS_DIR = ROOT_DIR / "mm_reels"


def run_cmd(cmd: List[str], cwd: Optional[Path] = None) -> Tuple[int, str]:
    res = subprocess.run(cmd, cwd=str(cwd or ROOT_DIR), capture_output=True, text=True)
    return res.returncode, (res.stdout + res.stderr).strip()


def get_media_duration(file_path: Path) -> float:
    """Return media duration in seconds via ffprobe, or 0.0 on failure."""
    if not file_path.exists():
        return 0.0
    ret, out = run_cmd([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(file_path),
    ])
    if ret == 0 and out.strip():
        try:
            return float(out.strip())
        except ValueError:
            pass
    return 0.0


def run_cutout(input_img: Path, output_png: Path) -> bool:
    cutout_script = SCRIPTS_DIR / "cutout.py"
    if not cutout_script.exists():
        print(f"[MM Pipeline] Error: {cutout_script} missing.")
        return False
    ret, out = run_cmd([sys.executable, str(cutout_script), str(input_img), str(output_png), "--check"])
    print(f"[Cutout] {out}")
    return ret == 0


def run_prep_plate(input_img: Path, output_plate: Path, blur: float = 0.0) -> bool:
    prep_script = SCRIPTS_DIR / "prep_plate.py"
    if not prep_script.exists():
        print(f"[MM Pipeline] Error: {prep_script} missing.")
        return False
    ret, out = run_cmd([sys.executable, str(prep_script), str(input_img), str(output_plate), str(blur)])
    print(f"[Plate] {out}")
    return ret == 0


def run_generate_frame_controls(scenes_csv: Path, tracks_csv: Path, output_csv: Path, fps: int = 60) -> bool:
    gen_script = SCRIPTS_DIR / "generate_frame_controls.py"
    if not gen_script.exists():
        print(f"[MM Pipeline] Error: {gen_script} missing.")
        return False
    if output_csv.exists():
        output_csv.unlink()
    ret, out = run_cmd([
        sys.executable, str(gen_script),
        "--scenes", str(scenes_csv),
        "--tracks", str(tracks_csv),
        "--fps", str(fps),
        "--output", str(output_csv),
    ])
    print(f"[Frame Controls] {out}")
    return ret == 0


def run_qc_audit(video_mp4: Path) -> bool:
    qc_script = SCRIPTS_DIR / "qc_motion.py"
    if not qc_script.exists():
        print(f"[MM Pipeline] Error: {qc_script} missing.")
        return False
    ret, out = run_cmd([sys.executable, str(qc_script), str(video_mp4)])
    print(f"\n{out}")
    return ret == 0


def scaffold_mm_project(slug: str, voice_file: Optional[Path] = None, dur: float = 35.0) -> Path:
    """Scaffold a clean reel project in mm_reels/<slug> using init_advanced_reel.py."""
    sys.path.insert(0, str(SCRIPTS_DIR))
    from init_advanced_reel import init_advanced_reel

    proj_dir = PROJECTS_DIR / slug
    if not (proj_dir / "index.html").exists():
        init_advanced_reel(str(proj_dir), duration=dur)

    if voice_file and voice_file.exists():
        audio_dir = proj_dir / "assets" / "audio"
        audio_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(voice_file, audio_dir / "voiceover.mp3")

    print(f"[MM Pipeline] Project ready: {proj_dir}")
    return proj_dir


def sync_voice_duration(proj_dir: Path, voice_path: Path) -> float:
    """Sync index.html duration to actual voiceover duration (+0.1s tail)."""
    dur = get_media_duration(voice_path)
    if dur <= 0:
        return 0.0

    dur_rounded = round(dur + 0.1, 2)
    index_html = proj_dir / "index.html"
    if index_html.exists():
        content = index_html.read_text(encoding="utf-8")
        updated = re.sub(r'data-duration="[^"]*"', f'data-duration="{dur_rounded}"', content)
        updated = re.sub(r"const END = [^;]*;", f"const END = {dur_rounded};", updated)
        if updated != content:
            index_html.write_text(updated, encoding="utf-8")
            print(f"[MM Pipeline] Synced index.html duration: {dur_rounded}s")
    return dur_rounded


def process_project_assets(proj_dir: Path) -> None:
    """Process sheets/04-image-assets.csv from assets/images_in/ into assets/img/."""
    assets_csv = proj_dir / "sheets" / "04-image-assets.csv"
    images_in = proj_dir / "assets" / "images_in"
    img_out = proj_dir / "assets" / "img"
    if not assets_csv.exists() or not images_in.exists():
        return
    img_out.mkdir(parents=True, exist_ok=True)

    with open(assets_csv, mode="r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            ref = row.get("reference_image", "").strip()
            kind = row.get("asset_kind", "").strip()
            if not ref:
                continue
            src = images_in / ref
            if kind == "cutout_png" and ref.endswith(".png"):
                stem = ref.rsplit(".", 1)[0]
                cut_src = next((images_in / f"{stem}{ext}" for ext in (".png", ".jpg", ".jpeg", ".webp") if (images_in / f"{stem}{ext}").exists()), None)
                dst = img_out / ref
                if cut_src and not dst.exists():
                    run_cutout(cut_src, dst)
            elif kind in ("tabletop_plate", "background_plate") and src.exists():
                dst = img_out / ref
                if not dst.exists():
                    run_prep_plate(src, dst)


def render_mm_video(slug: str, fps: int = 60) -> Path:
    """Single-render low-heat HyperFrames build + loudnorm (-14 LUFS) + raw cleanup."""
    proj_dir = PROJECTS_DIR / slug
    raw_mp4 = proj_dir / f"{slug}_raw.mp4"
    final_mp4 = proj_dir / f"{slug}_final.mp4"
    npx_bin = "npx.cmd" if sys.platform == "win32" else "npx"

    ret, check_out = run_cmd([npx_bin, "hyperframes", "check"], cwd=proj_dir)
    if ret != 0:
        raise RuntimeError(f"hyperframes check failed:\n{check_out}")

    ret, out = run_cmd(
        [npx_bin, "hyperframes", "render", "--low-memory-mode", "--output", str(raw_mp4), "--fps", str(fps)],
        cwd=proj_dir,
    )
    print(out)
    if ret != 0 or not raw_mp4.exists():
        raise RuntimeError(f"HyperFrames render failed: {out}")

    if not run_qc_audit(raw_mp4):
        raise RuntimeError("qc_motion.py failed; fix motion before finalizing.")

    ret, norm_out = run_cmd([
        "ffmpeg", "-y", "-i", str(raw_mp4),
        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1:LRA=11",
        "-c:a", "aac", "-b:a", "192k", str(final_mp4),
    ])
    if ret != 0:
        raise RuntimeError(f"loudnorm failed: {norm_out}")

    raw_mp4.unlink(missing_ok=True)
    print(f"[OK] [MM Pipeline] Final Master (1 MP4 only): {final_mp4}")
    return final_mp4


def main():
    p = argparse.ArgumentParser(description="Meanwhile Mayank (MM) Style Reel Pipeline")
    p.add_argument("--slug", required=True, help="Project folder name under mm_reels/")
    p.add_argument("--voice", default=None, help="Path to voiceover MP3 audio")
    p.add_argument("--fps", type=int, default=60, help="Framerate (default 60 cloud / 30 low-heat local)")
    p.add_argument("--render", action="store_true", help="Run check + low-heat render + qc + loudnorm")
    p.add_argument("--qc", action="store_true", help="Run QC audit on existing final export")
    args = p.parse_args()

    if args.qc:
        sys.exit(0 if run_qc_audit(PROJECTS_DIR / args.slug / f"{args.slug}_final.mp4") else 1)

    voice_p = Path(args.voice) if args.voice else None
    proj_dir = scaffold_mm_project(args.slug, voice_p)

    voiceover = proj_dir / "assets" / "audio" / "voiceover.mp3"
    if voiceover.exists():
        sync_voice_duration(proj_dir, voiceover)

    process_project_assets(proj_dir)

    scenes_csv = proj_dir / "sheets" / "01-scene-plan.csv"
    tracks_csv = proj_dir / "sheets" / "03-motion-tracks.csv"
    controls_csv = proj_dir / "sheets" / "frame-controls.csv"
    if scenes_csv.exists() and tracks_csv.exists():
        has_tracks = sum(1 for _ in tracks_csv.open(encoding="utf-8")) > 1
        if has_tracks:
            run_generate_frame_controls(scenes_csv, tracks_csv, controls_csv, fps=args.fps)

    if args.render:
        render_mm_video(args.slug, fps=args.fps)


if __name__ == "__main__":
    main()
