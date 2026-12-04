# Fast Unified Reel Rules (All Guides & References Distilled)

> Read THIS ONE file for fast execution. Deep docs stay linked below — open them only when needed.

## 1. Intake & Script (`references/script_writing.md`, `references/mayank_10m_playbook.md`)
- Ask once (if missing): topic, target length (`45/60/95/120s`), language, trusted fact/source, voiceover/music.
- **3 Channel Script Archetypes (`~2.8 words/sec`, `95–130s` default ~270–375 Hinglish words; or proportional `45–60s`):**
  1. `True Incident`: Cold Shock -> Exact Date/Place -> Debunk False Belief -> Micro Mechanism (`200x`) -> Institutional Stat + Case 2 -> Protocol -> Share CTA (`bvPhAzbTDfI`).
  2. `Myth-Buster`: Contrarian Question + Early Follow Lock -> Scientific Definition -> Study Cause -> Verdict (`NAHI`) -> Scarier Rumor + CDC Distinction -> Kitchen Fix + Verdict (`jrOnNWELZQA`).
  3. `Experiment + Delayed Mechanism`: Extreme Question -> Case + Open Loop -> **Mechanism Science BEFORE Payoff** -> Escalating Day Timeline -> Twist + Proof -> Bookend Loop CTA (`FtrB5p258k0`).
- **Visual-First Rule:** Every sentence MUST name a concrete prop, counter, organ, date, or cited authority (no pure philosophy).

## 2. Scaffold & 6 Sheets (`guides/03-SCRIPT-TO-CSV.md`, `../portable-video-formula/examples/`)
- Run `python .claude/skills/meanwhile-mayank-style-reels/scripts/init_advanced_reel.py mm_reels/<topic>_v1 <seconds>`.
- **Template Lock:** Never rewrite `templates/starter/` CSS, `Anton` fonts, or GSAP helpers (`show`, `whipIn`, `tiltIn`, `drop`, `roll`, `look`, `shake`, `rack`, `fgWipe`, `title`). Copy & edit only topic scenes, props, titles, and audio cues. Never copy old reel topic code (`examples/chai_v4/` is technique-only).
- Fill `BEAT_SHEET.md`, `IMAGES_NEEDED.md`, and `sheets/00-project-brief.md`..`06-qa.csv` cleanly without over-analyzing.

## 3. Images (`guides/01-IMAGE-STYLE.md`, `assets/library/CATALOG.md`, `../portable-video-formula/visual-references/`)
- **Library first:** Reuse matching plates/props from `assets/library/`.
- **Missing prompts only:** Stylized 3D Blender/Octane studio look, **no baked text/watermarks**.
  - Plates (`9:16`): dark/clean top 30% headroom for titles. Run `python scripts/prep_plate.py --all`.
  - Cutout props: single object on flat grey/contrasting background. Run `python scripts/cutout.py ... --check` (add `--mode color` for pale items).

## 4. Paper Cutout Animation & 5-Track Motion (`guides/02-MOTION-CAMERA.md`, `references/camera_to_explain.md`, `motion_vocabulary.md`, `mayank_10m_playbook.md`, `reference_reels.md`)
- **Paper Cutout Animation (NEVER Photo Transitions):** Never build a reel by swapping full-screen baked JPG photos every 2s. Keep **3–5 clean empty worlds** and animate **multiple independent PNG cutouts + State A->B swaps + organic props** acting out the story on screen (approach -> strike/contact -> reaction/transform -> settle, like `snakebite` & `chai_v4`).
- **Zero static holds (>2s):** Camera (`.cam`) ALWAYS drifts or moves (`look()`), PLUS add continuous Living-Frame micro-motion (`breathe()`, `heartbeat()`, `wobbleNeedle()`, embers/dust, window sky tint shifts) alongside independent Subject, Hero Prop, Contact (`shake`), `highlightDraw()`, and Type tracks.
- **3 Visual Modes:** `Location/Diorama` (panoramic wide room travel), `Exhibit Board` (horizontal multi-sheet slide), `Mechanism/Diagram` (live blood/synapse traffic).
- **Clean transitions only:** `whipIn`, `tiltIn`, `fgWipe` (250ms), `whipBlur()`, `cornerPeel()`, `tearSplit()`, `needle()`/`wobbleNeedle()`, `stepFlip()`, `highlightDraw()`, `rack()` focus blur, zoom-through (see `references/mayank_10m_playbook.md` §8–§10). **Do NOT add tacky 2D SVG circles/stick-lines or center `.crease` over 3D renders.**
- **Motion target:** `qc_motion.py` PASS (`median/2s >= 6.0`, aim `>= 9.5`; `still <= 5%`, aim `0%`).

## 5. Titles, Worlds & Audio (`references/titles_overlay_worlds.md`, `sound_and_music.md`)
- **Anton Titles:** Top-left (`x=97, y=272`), **1–3 punchy words per line** (`L1: 92px`, `L2: 140px` gradient). Verify fit with `python scripts/fit_titles.py`.
- **Audio:** Voiceover `1.0`, tactile SFX (`whoosh_soft`, `metal_click`, `boom_low`, `ding_bell`, `swoosh_light`) at `0.12–0.18` on transitions/impacts; normalize final to `-14 LUFS`.

## 6. Fast Pre-Flight & Single Render (`guides/04-VOICE-AND-QA.md`, `mistakes_and_layout.md`, `reference_gaps.md`, `style_analysis.md`)
- Run **once**: `npx hyperframes check` (`0` errors) + **1 quick snapshot** on key scenes. Do not loop endlessly analyzing.
- Render **once**: `.github/workflows/render-reel.yml` (GitHub cloud at **`60 fps`**, **0% laptop load**) OR local `npx hyperframes render --low-memory-mode --fps 30` -> `qc_motion.py` -> `loudnorm -14 LUFS` -> delete raw `.mp4`.
