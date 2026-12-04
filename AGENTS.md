# Agent Instructions — Fast Mode (Antigravity / Codex / Gemini CLI)

- **Primary Rulebook (Read First, Once):** `.claude/skills/meanwhile-mayank-style-reels/FAST_RULES.md` (distills `SKILL.md`, all `guides/`, all `references/`, and `../portable-video-formula/`). Open deep docs only if a specific edge case requires them.
- **Mobile Planner:** `gemini-mobile/GEM_INSTRUCTIONS.md` · **Cloud Render (0% Laptop Heat):** `.github/workflows/render-reel.yml`

## Fast Execution Rules (3-Turn Turbo Pipeline)
1. **Act Fast, No Over-Analysis (Target 3 Turns Total):**
   - **Turn 1:** Read `FAST_RULES.md` + `CATALOG.md` -> `init_advanced_reel.py` + `edge-tts` VO -> write `SCRIPT.md`, `BEAT_SHEET.md`, `sheets/` + spawn parallel `image-generator` subagents.
   - **Turn 2:** Run `cutout.py` (`--mode studio` default, 0.2s zero-download) + `prep_plate.py` -> write complete `index.html` immediately.
   - **Turn 3:** Run **1 single** `npx hyperframes check` + 1 quick snapshot -> push to `main` for cloud render. Never loop multi-round micro-tweaks or download 1 GB `rembg` models.
2. **Master Template Lock:** Initialize new reels with `python .claude/skills/meanwhile-mayank-style-reels/scripts/init_advanced_reel.py mm_reels/<topic>_v1 <seconds>`. Keep `templates/starter/` CSS, `Anton` fonts, and GSAP helpers locked; only swap topic scenes, props, titles, and audio timestamps. Never copy an old reel's topic code.
3. **Paper Cutout Animation (No Photo Slideshows):** Animate multiple independent PNG cutouts acting out the story (approach -> contact/strike -> State A/B swap -> settle) over clean empty background worlds, rather than swapping full-screen baked photos every 2s. Use continuous camera pans/zooms, `whipIn`, `fgWipe`, `rack`, and impact `shake`. Never draw floating 2D SVG circles/stick-lines or a center `.crease` line over 3D renders.
4. **Single-Render & Low-Heat:** Verify once (`npx hyperframes check` + 1 targeted snapshot), then render **once** via `.github/workflows/render-reel.yml` (0% laptop load) OR `npx hyperframes render --low-memory-mode --fps 30`. Run `qc_motion.py` + `loudnorm (-14 LUFS)` and delete raw `.mp4` so **only 1 final `.mp4`** exists.
5. **Post-Upload Cleanup:** Whenever the user says they uploaded a video, immediately delete its rendered `.mp4` from the workspace while keeping `index.html`, `sheets/`, and `assets/`.
