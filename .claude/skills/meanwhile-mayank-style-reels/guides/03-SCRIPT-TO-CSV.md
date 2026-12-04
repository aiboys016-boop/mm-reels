# 03 — Script → scenes → CSV

## Intake and beats

Record the user's exact script, audience, language, outcome and requested deliverable. Determine target duration, format/aspect, fps and voice when needed; ask only for consequential gaps. If proposing a 9:16 / **60-fps** cloud target (or 30-fps low-heat local draft), label it an assumption, not a rule. If the user asks only for planning, do not claim to have made images/video/voice. Verify important factual claims or mark them pending, particularly medical/safety material.

Break at **changes of story meaning or necessary shot/action**, not at arbitrary equal sentence lengths. Hook, context, misconception, hero object, mechanism, result and callback are available functions, not mandatory sections. Keep voice natural and fit timing to speech; with no final audio, all voice timing is provisional. A scene may span several seconds, and multiple scene IDs can appear inside one second.

## Template mapping

Copy files under `../templates/` to a separate new project; the CSV originals are header-only. Fill `00-project-brief.md` with the script, duration, exact FPS/timebase, user constraints, voice/asset status and rights first. Record the same project fps in scene and second rows; if using the Python expander its `--fps` must match the scene FPS.

1. **`01-scene-plan.csv`:** one row per scene/shot. Time (seconds + 0-based half-open frames), story beat and exact VO; visual mode/subject/action; camera, character, prop and FX separately; editable text cues and transition; asset IDs; per-scene image prompt, negative guidance, motion brief; planned audio; continuity, source/status/notes.
2. **`02-second-map.csv`:** one row per full second and one last partial interval as needed, including actual action or purposeful hold, relevant scene IDs and voice/text/sound cue. No forced cut at each boundary; cross-scene transition can list two IDs. If duration/fps or narration changes, update both plans.
3. **`03-motion-tracks.csv`:** optional renderer-neutral numeric channels, independently keyed by `track_id`, scene and half-open frame segment. Consistent layer/property/unit for a track across segments. Tracks fit their scene; overlaps within the same track are rejected by the included utility.
4. **`04-image-assets.csv`:** one asset per row with scene IDs, stable identity, opening pose, composition, light, prompt, reference, status, depth/rig and licence. Distinguish an image from a 3D model, rig or usable cutout.
5. **`05-audio-plan.csv`:** exact voice line, actual source/availability, time, planned music/SFX and listening status. Existing ASR is unverified and does not replace an approved recording.
6. **`06-qa.csv`:** separate facts/rights, visuals/action/contact, camera/text/continuity, sound sync, export checks, real-time human review and user approval. Empty/pending means not completed.

Use UTF-8 CSV and proper CSV quoting for Hindi, commas and quotes (a real CSV writer or spreadsheet export). Asset IDs should be stable across scenes. Status should say `PLANNED`, `IN_PROGRESS`, `BLOCKED`, `RENDERED` or `REVIEWED` as appropriate; these are not proof of approval.

## Example in this pack

`../examples/scene-plan-example.csv` is a **fictional six-second key** demo: 0–2 s question/key, 2–4 s hand approaches and lifts, 4–6 s hold/resolution. `../examples/second-map-example.csv` adds six action/hold rows; `../examples/image-assets-example.csv` lists a table, key and hand. These are planned, not generated assets, voice or video. `../examples/motion-tracks-example.csv` is an authored camera/hand/key/type plan; `../examples/frame-controls-example.csv` is its numeric expansion.

For this demo at 60 fps: scene ranges are `[0,120)`, `[120,240)`, `[240,360)`; no extra frame 360. Add or remove scenes, alter duration/fps and write new original prompts for the real script. A fictional example must never be presented as the user's case or the original creator's settings.

## Optional numeric CSV expander

Python 3 standard library is sufficient; from the extracted `portable-video-formula` directory:

```bash
python scripts/generate_frame_controls.py \
  --scenes examples/scene-plan-example.csv \
  --tracks examples/motion-tracks-example.csv \
  --fps 60 --output new-demo-frame-controls.csv
```

The output path must be new; the tool refuses overwrite. To use a real project, author your own scene and numeric-track CSVs. It only interpolates already-authored tracks and validates basic intervals; it is **not** an AI script interpreter, animation renderer, 3D rig, video generator or creative QA check. Each renderer requires separate track/property mapping. See the tool's `--help` and `02-MOTION-CAMERA.md`. It supports integer fps 1–240, not fractional NTSC timebases.

## Example output contract when a user provides a new script

- Editable scene CSV preserving exact narration and script meaning, with visual/asset prompts and independent movements.
- Second-map CSV with actions/holds and cue timing, not fabricated new cuts.
- Image asset prompts/identity list, motion directions, sound plan and proposed transition/continuity.
- Optional authored frame-control CSV only when useful and properly wired to a renderer.
- A short assumptions, factual verification, voice/asset availability, rights and QA ledger. If asked to create actual media, separately report which images/audio/video exist and which do not.
