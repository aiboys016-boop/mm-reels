---
name: meanwhile-mayank-style-reels
description: >-
  Makes 9:16 science / myth-buster explainer Reels and Shorts in the tactile 3D-studio style of Meanwhile
  Mayank's new reels, the way the approved "Chai & Iron" demo was built: layered sets of cut-out props, a beat
  every 2 s, a camera that never stops, props that drop and stack, split-flap counters, pinned source cards,
  big two-line Anton titles, the notebook crease and holes, tactile SFX and a dark-to-calm music switch. Free
  and local (HyperFrames, rembg, whisper.cpp, ffmpeg), no paid credits. "/meanwhile-mayank-style-reels start"
  runs a guided start for beginners: setup check and install, then all questions at once (topic, script or
  voice-over, length, images, music); "continue" resumes a reel from its PROGRESS.md. Use it whenever the user
  says "Meanwhile Mayank style", "MM style", "like the chai video", "tactile 3D explainer reel", "science reel
  with props", or wants a Hindi/Hinglish voice-over or topic turned into a reel like this, or to fix a reel in
  this style that looks like a slideshow.
---

# Meanwhile Mayank style reels

Turn a voice-over into a reel that looks like a small physical science set filmed on a table: things land,
stack, light up and get pushed while the camera keeps moving and a two-line title names each phrase.

## 0. `start` and `continue`: the guided way in (assume a beginner)

The user may have never used a terminal. Explain each step in one or two plain sentences, say what happens next
and exactly what you need from them, and never leave them guessing which file or folder you mean (give full paths).

**`/meanwhile-mayank-style-reels start`** (or any first request for a reel in this style):
1. **Setup check.** Run `scripts/check_setup.sh` (from this skill's folder; `scripts/` paths below are relative to it).
   It prints a table and writes `~/.mm-reels/env.sh`.
   - **READY:** say so in one line and go on.
   - **Something missing:** show the user the missing items in plain words, what each is for, and the total
     download (about 1.5 GB if everything is missing), and **ask: "Can I install these now?"** Only after a clear
     yes, run `scripts/check_setup.sh --install` (in the background if it is slow), then run the check again.
   - **Homebrew missing** (macOS): it needs the user's Mac password, so you cannot install it. Give them the one
     command the script prints, ask them to paste it into Terminal and tell you when it's done, then re-run the check.
   - **Native Windows (PowerShell):** Python scripts (`init_advanced_reel.py`, `prep_plate.py`, `cutout.py`, `fit_titles.py`, `qc_motion.py`, `generate_frame_controls.py`) and `npx hyperframes` run **directly on Windows PowerShell** (no WSL2 needed). Use `.github/workflows/render-reel.yml` for 0%-laptop-load cloud rendering.
   - **Phone only (Gemini app, Claude app without a computer):** the render cannot run on a phone. Offer what a
     phone can do (script, beat sheet, image prompts: see `gemini-mobile/GEM_INSTRUCTIONS.md` in the repo) and
     tell them the render needs a computer or a cloud Linux session.
   - **Other agents (Gemini CLI, Antigravity, Codex):** this same SKILL.md works; `AGENTS.md` / `GEMINI.md` at the
     repo root point to it. Where a step says "ask the user", ask in chat; where it says "background", use that
     agent's own way of running a long command.
   - Before running any script later in the session: `source ~/.mm-reels/env.sh`, and run Python scripts with
     `"$MMPY" scripts/<name>.py` (that Python has Pillow + numpy).
2. **Ask all the start questions in ONE message:** copy the message in `references/start_questions.md`. Wait
   for the answers. Don't ask again for what they answered; use the defaults for what they skipped and say so.
3. **Restate the plan** in 3–4 lines, create the reel folder with `scripts/new_reel.sh <folder> <length>`, and
   write the answers into its `PROGRESS.md`.
4. **Branch on what they have** (`references/start_questions.md`, "After the answers"):
   - topic only → write the script (`references/script_writing.md`), get an OK, ask them to record it;
   - a script → check it and suggest fixes, then ask them to record it;
   - a voice-over → convert it into the reel and continue with Workflow step 2 below.
5. From here follow **§4 Workflow**. After every step, tick it in `PROGRESS.md` and write what you are waiting for
   under "Waiting on the user". Stop and wait at each user step: script OK, recording, beat sheet OK, missing
   images, music preview, review notes, "render".

**`/meanwhile-mayank-style-reels continue`**: ask for the reel folder if it isn't clear, read its `PROGRESS.md`,
re-run the setup check quickly (silently if READY), say in two lines where it stands, and carry on from the
first unticked step.

**What is in this skill**

| Path | What it is | When to open it |
|---|---|---|
| `GUIDE.md` | The same workflow as a plain step-by-step guide for the user (what the user does, what Claude does) | When the user asks how the skill works |
| `examples/chai_v4/` | The approved V4 chai demo: full `index.html`, images, SFX, silent voice + music placeholders, beat sheet, image prompts | Before building: copy moves from it |
| `templates/starter/` | A clean 10 s composition with every helper used once (via `scripts/new_reel.sh`) | Start of every new reel |
| `templates/*_TEMPLATE.md` | Script, beat sheet, image-prompt list and progress checklist (copied in by `new_reel.sh`) | Start, then workflow steps 3–4 |
| `references/start_questions.md` | The one message of start questions, and what to do with each answer | `start` |
| `references/script_writing.md` | How to write or check the script: length → words, the 6 steps, the ★ Fix line | When the user has no voice-over yet |
| `references/motion_vocabulary.md` | Every camera move, prop move and counter, with GSAP values | While writing the beat sheet and the timeline |
| `references/camera_to_explain.md` | Which camera move explains which kind of line (push = name it, travel = cause → effect, pull-back = how many…), rules, the `look`/`follow`/`shake`/`rack`/`depth` helpers | While filling the beat sheet's Camera column |
| `references/titles_overlay_worlds.md` | Title sizes, colours and entrance; notebook overlay; the background worlds | Titles and overlay |
| `references/sound_and_music.md` | SFX placement, levels, the dark → calm music switch | Sound |
| `references/mistakes_and_layout.md` | The user's 5 review notes, layout rules, every mistake already made once | **Before building and again before showing** |
| `references/reference_reels.md` | What each of the 12 reference reels teaches, and where to look | When you need an idea for a beat |
| `references/mayank_10m_playbook.md` | Pure production & animation rules (wide pans, 250 ms highlights, match-cut + rack focus, state-swaps, scale metaphors, bookend & zero dead frames) | Before planning any new beat sheet |
| `guides/` | **Portable Video Formula Guides**: `01-IMAGE-STYLE.md`, `02-MOTION-CAMERA.md`, `03-SCRIPT-TO-CSV.md`, `04-VOICE-AND-QA.md` | Core anti-slop visual grammar, 5-track motion, CSV workflow, and QA |
| `templates/sheets/` | **The 6 Planning Sheets**: `00-project-brief.md`, `01-scene-plan.csv`, `02-second-map.csv`, `03-motion-tracks.csv`, `04-image-assets.csv`, `05-audio-plan.csv`, `06-qa.csv` | Deep pre-production and second-by-second choreography |
| `../portable-video-formula/` | Comparative research, 15 motion strips, 5 visual-reference frames, and CSV examples | When analyzing motion curves, physics, or scene breakdowns |
| `scripts/init_advanced_reel.py` | Cross-platform Python initializer copying starter code canvas + 6 planning sheets | Start of any new advanced reel |
| `scripts/generate_frame_controls.py`| Expands authored numeric track CSVs into per-frame control curves | When using numeric motion tracks |
| `references/style_analysis.md`, `reference_gaps.md` | The first study of the style, and why the slideshow version failed | Background reading |
| `assets/library/` | **Every plate and prop already made** (10 plates, 21 cut-out props, 7 old baked scenes, 24 uncut originals) with `CATALOG.md` and preview sheets | Workflow step 4, before asking for any image |
| `scripts/` | `check_setup.sh`, `new_reel.sh`, `init_advanced_reel.py`, `transcribe.sh`, `fit_titles.py`, `prep_plate.py`, `cutout.py`, `generate_frame_controls.py`, `music_bed.sh`, `qc_motion.py`, `contact_sheet.sh`, `loudnorm.sh` | At their workflow step |
| `assets/` | Anton font (OFL), grain, 4 world plates, 8 SFX made in code (`scripts/make_sfx.sh`), no music: the user brings their own (licences: `assets/LICENSES.md`) | Copied in by `new_reel.sh` / `init_advanced_reel.py` |

---

## 1. The three rules (why the first attempt failed and V4 passed)

The first attempt was 7 still pictures with a slow zoom: it played like a slideshow. The reference reels are
**small sets where objects and the camera move on every phrase.** So:

1. **A scene is layers, never one image.** A *plate* (empty background, nothing in the top 30%, ideally bigger
   than the frame so the camera can travel), *props* (each object generated alone on flat grey, then cut out
   into a transparent PNG), and *states* (the same plate or prop with one thing changed: lit/dead coal,
   open/closed padlock, plain/red map). Moving separate layers is what makes it feel physical.
2. **Something in the picture changes every 2 seconds or less.** A prop lands, a state swaps, a hand acts, a
   fill spreads, a counter rolls, the camera reframes. A slow zoom alone is not a beat.
3. **The camera is alive.** Every scene sits in a `.cam` wrapper that always drifts (1.00 → 1.05) and makes at
   least one deliberate move (punch-in, reframe, whip, tilt, zoom-through). Shots join by a camera move or an
   object that carries across the cut, rarely by a plain cut, never by a crossfade.
   **And the camera explains:** each deliberate move goes to what the voice names, on that word (push in on
   "tannin", ride the arrow from cause to effect, pull back on "57% log", shake on "lock").
   Plan it per phrase as `move → target (on "word")` with `references/camera_to_explain.md`.

**Motion gate:** `"$MMPY" scripts/qc_motion.py out.mp4` must PASS (median picture motion per 2 s ≥ 6.0 with the
title zone ignored, ≤ 5% still windows). **Target `median/2s >= 9.5` and `0%` still windows** to match top-performing
3.7M–11M reference reels (9.36–11.82 / 0%). The gate catches a slideshow; it does not prove the style, so rules 1–3 and the review
still apply.

---

## 1B. Anti-AI-Slop & 5-Track Motion Directing (Portable Formula Fusion)

To make a truly elite reel that beats the 10M+ reference benchmark, adhere to `guides/01-IMAGE-STYLE.md`, `02-MOTION-CAMERA.md`, `references/mayank_10m_playbook.md`, and these **6 Production Upgrades**:
- **3D Stylized Blender/Octane Diorama Look (Zero Flat SVG Stickmen):** Generate rich saturated 3D diorama plates & isolated `#808080` prop cutouts (warm rim light, shallow DOF) matched to each topic. Never fall back to flat 2D stick figures.
- **6–14 s Continuous Spatial Worlds:** Hold coherent worlds using wide-canvas pans, **250 ms foreground whip-wipes**, and **radial zoom-throughs** (`scale 1 -> 3.8` + blur) instead of hard-cutting every 2 s.
- **Mandatory State-Swap & Posture Transformations:** Every hero prop/character should transform (`State A -> State B`: e.g. rusty -> clean, arms down -> raised, head back -> turned, dry -> hydrated) instead of just sliding static PNGs.
- **Macro Zoom-Through, Fiber Growth & Particle Depth:** Mechanism scenes (`Mode C`) pair 3D cutouts with growing vector nerve/signal paths (`draw()`), `1–3 px` concentric ripple rings, and `depth()` parallax particles.
- **Real Hand / Limb Interaction & Everyday Scale Props:** Use foreground hands interacting with props + real scale/metaphor objects (pencil, luggage tags + live waveforms, split-flap counters).
- **Ultra-Short Screen Titles:** Keep Hinglish in voiceover, but keep on-screen Anton titles to **1–3 punchy words** (0.3 s readability).

### 1. The 5 Independent Tracks (Zero Slop Zooms)
"Whole image moving" is **NEVER** acceptable. Every beat plans five separate tracks:
1. **Camera Track (`.cam`):** Drift, slow push, pull-back, tilt, look-at trajectory. Camera move serves story attention, not random shaking.
2. **Character / Hand Track:** Poses, reach, grasp, joints (shoulder/elbow/wrist), follow-through. Never teleport limbs.
3. **Hero Prop Track:** Separate cut-out object, translation, rotation, scale, landing coordinates, and physical stack order.
4. **Interaction / Contact Track:** Real physical contact! Anticipation → impact squish → collision reaction → damping settle. Grounded shadows that contract on landing.
5. **Screen-Space Type Track:** Anton Title L1 & L2 rising from mask, pinned evidence cards, split-flap counters, safe mobile margin.

### 2. The Three Visual Modes (Choose per Beat)
- **Mode A (Location / Human):** Grounded narrative scene (room, table, dusk street, overhead view). Establishes human context and stakes.
- **Mode B (Exhibit Board):** Isolated hero prop placed on clean surface (mustard notebook paper, walnut desk, jewel-tone plate). Numbers, comparisons, counters, scale cards.
- **Mode C (Mechanism / Diagram):** Macro cutaways, flow lines, particles, cross-sections. Visually connects the exterior object to the invisible internal science.

### 3. Physics of Action Sequence
Every significant action must follow the natural kinetic arc:
$$\text{Start Pose} \longrightarrow \text{Anticipation} \longrightarrow \text{Travel} \longrightarrow \text{Contact / Impact} \longrightarrow \text{Reaction / Rebound} \longrightarrow \text{Settle & Rest}$$
Props landing on tables get a synchronized drop SFX + impact squish (`scaleY: 0.88, scaleX: 1.08` for 0.08s) + shadow contraction.

---

## 2. Pacing

| | Reference (per 40 s) | Rule |
|---|---|---|
| New set or camera framing | 12–13 | one every ~3 s |
| Title pairs | 9–15 | one pair per spoken phrase |
| Longest time with no picture change | ~1.5 s | ≤ 2 s |
| Hook | 3 setups with an action in the first 4 s | 3 actions before the question title lands |

Clear the title (0.12 s fade) just before a transition; the next Line 1 comes 0.1–0.3 s after the new shot settles.

## 3. The look in one screen (details in `references/titles_overlay_worlds.md`)

- **Titles:** Anton, top-left at x = 97 px, cap top y ≈ 280 px. Line 1 = 92 px warm cream. Line 2 = 140 px,
  a vertical gradient with a glow of the same hue: pink (danger / big number), peach (story / time / place),
  gold (question / fact), cyan (science), violet (brain / calm), lime (the fix). Line 2 rises from a mask,
  blurred → sharp, on the stressed word. 2–4 words per line, Hinglish fine, never subtitles. Each line must fit
  in 80% of the width: `scripts/fit_titles.py`.
- **Notebook overlay on every frame:** a strong top vignette, soft fold crease at x = 62.5%, 7 punched holes at
  x = 4%, grain at 7%. Copy the `#vig` + `#overlay` block from the starter; don't redraw it.
- **Worlds:** mustard notebook paper (with faint ruled lines), walnut desk, jewel-tone biology (emerald,
  burgundy, indigo, teal), story sets (room, bed from above, window, street at dusk), real people only from
  behind, from above or hands only.
- **Numbers are objects:** a cream split-flap plate with a red double border and a red unit printed on it, or a
  brass date plate; a fact gets a pinned cream evidence card with real serif text and its real source.

---

## 4. Workflow

Everything is free and local. Run scripts from the skill folder (paths below are relative to it).

1. **Start the reel** (done by `start`, §0). Run `scripts/new_reel.sh <reel_folder> <seconds>` or cross-platform Python `python scripts/init_advanced_reel.py <reel_folder> <seconds>`. It copies the starter composition, Anton, grain, world plates, SFX, the four markdown guides, AND the 6 Portable Formula sheets into `<reel_folder>/sheets/`. Default folder: `mm_reels/<topic>_v1`. Bring the voice-over in with
   `ffmpeg -i <their file> -ar 48000 -b:a 192k <reel_folder>/assets/audio/voiceover.mp3` (any format works).
   Never reuse an old folder: each attempt is a new `_vN`.
2. **Voice first.** `scripts/transcribe.sh <reel_folder>/assets/audio/voiceover.mp3 <reel_folder>/transcript`
   writes `words.tsv` (start, end, word). Find the pauses between phrases; they are the beat boundaries.
   If it warns that a word lasts over 1.5 s, whisper lost sync there: re-run that span alone and add the offset back.
3. **Deep Planning & Beat Sheet before any image** (`BEAT_SHEET.md`, `<reel>/sheets/01-scene-plan.csv`, `02-second-map.csv`, `03-motion-tracks.csv`):
   Read `guides/03-SCRIPT-TO-CSV.md`, `guides/02-MOTION-CAMERA.md`, `references/camera_to_explain.md`, `references/motion_vocabulary.md`, `references/mayank_10m_playbook.md`, `references/reference_reels.md`, and `../portable-video-formula/examples/`.
   Map time, spoken words, title L1 / L2, visual mode (Location vs Exhibit vs Mechanism), 5-track motion (Camera, Subject, Prop, Contact, Screen Type), SFX (`references/sound_and_music.md`), and object rest boxes. Fill `<reel>/sheets/00-project-brief.md` to lock fact claims and safety.
   Tick the checklist (≤ 2 s gaps, framing every ~3 s, 3-action hook, titles fit, no rest boxes crossing) and **mark the music switch row** (the first "fix" line). **Show the beat sheet to the user and wait for an OK** before asking for images.
4. **Images: library first & Anti-Slop prompts.** Look at `assets/library/_preview_props.jpg` and `_preview_plates.jpg`, read `assets/library/CATALOG.md`, and copy every plate or prop that fits into `<reel>/assets/img/`. List them under "Reused from the library" in `IMAGES_NEEDED.md` (from `templates/IMAGES_NEEDED_TEMPLATE.md`) and `<reel>/sheets/04-image-assets.csv`. Then write one prompt per missing plate, prop, state and hand following `guides/01-IMAGE-STYLE.md` and `../portable-video-formula/visual-references/README.md` (no baked text, isolated objects, consistent lighting, grounded shadows). User generates into `<reel>/assets/images_in/`. Then:
   - plates: `python scripts/prep_plate.py --all <reel>/assets/images_in <reel>/assets/img` (1080x1920, or an overscan size for travel);
   - props: `python scripts/cutout.py IN.png <reel>/assets/img/P1_x.png --check`; for pale objects and paper sheets add `--mode color`. **Look at every `_check.png`** for halos and holes.
   - states: check that A and B line up; if not, make one from the other or shift it.
   - after approval, save good new assets to `assets/library/` so future reels need fewer generations.
5. **Build** `index.html` (1080x1920, **60 fps** cloud default / 30 fps local draft) from the beat sheet and scene plan, using `templates/starter/index.html` helpers (`show`, `drop`, `roll`, `draw`, `whipIn/Out`, `whipBlur`, `cornerPeel`, `stepFlip`, `breathe`, `heartbeat`, `wobbleNeedle`, `highlightDraw`, `tiltIn/Out`, `title`, `fgWipe`, `tearSplit`, `needle`, `look`, `shake`, `rack`), `references/titles_overlay_worlds.md`, `references/sound_and_music.md`, `references/mayank_10m_playbook.md` (§8–§10), and studying Paper Cutout motion patterns in `examples/chai_v4/index.html` (without copying old topic scenes). Layer order: empty world plate → back cutouts → contact shadows → front cutouts → acting hands → particles. Above all scenes: traveller layer, then `#vig`, titles, subtle notebook grain/vignette (zero center `.crease` over 3D renders).
6. **Music bed.** `scripts/music_bed.sh assets/music/bgm_dark_epic.mp3 assets/music/circle_lofi.mp3 <reel>/assets/audio/voiceover.mp3 <switch_s> <length_s> <reel>/assets/audio/bgm_mix.wav` (or ffmpeg ducking per `references/sound_and_music.md`). Add `<audio id="bgm" src="assets/audio/bgm_mix.wav" … data-volume="1.0">`. Send user `_preview.mp3`.
7. **Check & Pre-Flight QA without rendering.**
   - `npx hyperframes check --json > check.json`, fix every syntax/timing error.
   - `npx hyperframes snapshot --at <the end of every beat>` and review contact sheet stills for overlaps, unreadable titles, and plate edges.
   - Verify `<reel>/sheets/06-qa.csv` checklist (`guides/04-VOICE-AND-QA.md`: physical contact, safe mobile margins, audio-word sync).
   - Go through `references/mistakes_and_layout.md`, `references/reference_gaps.md`, and `references/style_analysis.md` item by item.
8. **Review, then render once.** Open `npx hyperframes preview` in the reel folder and wait for review notes. When ready to render, run **once** via `.github/workflows/render-reel.yml` on GitHub Actions (**`60 fps` default, 0% laptop load**) OR locally (`npx hyperframes render --low-memory-mode --output <reel>_raw.mp4 --fps 30`). Then run `python scripts/qc_motion.py <render>.mp4` (must PASS), `ffmpeg` `loudnorm` (`-14 LUFS`, `-c:v copy`) to `<reel>_final.mp4`, and delete `<reel>_raw.mp4` so **only 1 final `.mp4`** remains.

## 5. Facts and honesty

- Put a source card only on a number you can source, and quote the source exactly (V4: NFHS-5, "57.0% of women
  aged 15–49 in India are anaemic"). A number from the user's script with no study gets no card.
- Some reference hook shots are real footage (a foot splashing, water pouring). Without paid image-to-video,
  build them as layered cut-out actions or use a free stock clip, and tell the user it is not 1:1.
- The style is studied from another creator. Build original sets and words; never use their footage, images,
  titles or voice, and never present a reel as theirs.

## 6. In the AST_BTS project (Grow With AST)

- Reel folders go in the video's folder (`09_Videos/<ID_Name>/06_Edit/<reel>_vN/`), not inside the skill.
- Review: `hub_live({project: "<reel folder>"})`, then stop and ask the user to leave notes in VideoHub and
  press "Send to Claude". Notes: `hub_notes` → fix the code → `hub_note_update`. Render only on request with
  `hub_render({project, mode: "full"})`; HyperFrames projects need no render script. Copy the render into the
  delivery folder under a new `_vN` name.
- rembg is installed at `07_Scripts/rembg_venv/bin/rembg` (`export REMBG=…` for `cutout.py`). Whisper model:
  `~/.whisper-models/ggml-large-v3-turbo-q5_0.bin`. More SFX and music: `02_Audio/Edit sound/`.
- Scripts follow `08_Styles/00_SCRIPT_RULES.md` (Pain → Poke → Fix → Payoff → Recap → CTA). The music switch
  sits on the first Fix line.
- `.hyperframes/credit-limit.json` stays `{"credits": 0}`; `media-use` only with `--local-only`. No captions unless asked.
