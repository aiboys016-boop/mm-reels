# Agent Instructions — Fast Mode (Antigravity / Codex / Gemini CLI)

- **Primary Rulebook (Read First, Once):** `.claude/skills/meanwhile-mayank-style-reels/FAST_RULES.md` (distills `SKILL.md`, all `guides/`, all `references/`, and `../portable-video-formula/`). Open deep docs only if a specific edge case requires them.
- **Mobile Planner:** `gemini-mobile/GEM_INSTRUCTIONS.md` · **Cloud Render (0% Laptop Heat):** `.github/workflows/render-reel.yml`

## Fast Execution Rules
1. **Act Fast, No Over-Analysis:** Read `FAST_RULES.md` + `assets/library/CATALOG.md` in 1 step, then build/edit directly. Never run repeated multi-round snapshots or re-analyze unchanged files.
2. **Master Template Lock:** Initialize new reels with `python .claude/skills/meanwhile-mayank-style-reels/scripts/init_advanced_reel.py mm_reels/<topic>_v1 <seconds>`. Keep `templates/starter/` CSS, `Anton` fonts, and GSAP helpers locked; only swap topic scenes, props, titles, and audio timestamps. Never copy an old reel's topic code.
3. **Paper Cutout Animation (No Photo Slideshows):** Animate multiple independent PNG cutouts acting out the story (approach -> contact/strike -> State A/B swap -> settle) over clean empty background worlds, rather than swapping full-screen baked photos every 2s. Use continuous camera pans/zooms, `whipIn`, `fgWipe`, `rack`, and impact `shake`. Never draw floating 2D SVG circles/stick-lines or a center `.crease` line over 3D renders.
4. **Single-Render & Low-Heat:** Verify once (`npx hyperframes check` + 1 targeted snapshot), then render **once** via `.github/workflows/render-reel.yml` (0% laptop load) OR `npx hyperframes render --low-memory-mode --fps 30`. Run `qc_motion.py` + `loudnorm (-14 LUFS)` and delete raw `.mp4` so **only 1 final `.mp4`** exists.
5. **Post-Upload Cleanup:** Whenever the user says they uploaded a video, immediately delete its rendered `.mp4` from the workspace while keeping `index.html`, `sheets/`, and `assets/`.
