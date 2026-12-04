# 02 — Motion and camera formula

## Separate the layers

| Track | Plan it independently | Check |
|---|---|---|
| Camera/framing | start/end framing, target, pan/push/pull/hold and timing | purposeful trajectory, stable target; camera-like source movement does not prove a real 3D camera |
| Character/animal | root path, pose and relevant joints, e.g. shoulder/elbow/wrist or snake head/body | believable articulation and follow-through, identity continuity |
| Prop | translation, rotation, size/depth, start state and final state | consistent object identity and pivot; no teleport/penetration |
| Interaction | approach, contact, attachment/release, reaction, settling and shadow | hand truly meets object; contact doesn't slide or pass through |
| Secondary FX | particles, smoke, cloth, lighting or shadow as appropriate | linked to cause, individual variation, no obstruction of the story |
| Type/graphics | separate screen-space entry, hold, exit and accent | readable duration, no accidental camera wobble, mobile safe area |
| Transition | outgoing direction, overlap/cut, shared anchor, incoming pose | no flash/ghost/double limbs, matched direction/identity |

“Whole image moves” is not a substitute for a hand, snake, coal or other object actually moving. **Paper Cutout Animation (Required):** Do NOT build scenes as a slideshow of full-screen photo transitions; keep fewer clean empty background worlds and animate multiple independent PNG cutouts, State A -> State B swaps, and physical collisions/reactions on top (approach -> contact -> reaction -> settle). A still can be a deliberate hold; don't invent movement in every scene. Camera moves only when they serve story/attention.

## Actions: start → anticipation → travel → contact → reaction → settle

For each important action write who moves first, where it starts/ends, speed and easing, where contact occurs, what follows, and what remains still. For a hand picking a key, the hand approaches, makes contact with a still key, then both move together, followed by a hold; the camera may stay still or move separately. At contact check grip, object pivot and shadow. For a falling prop, plan separate pieces/rotation, gravity, collision and impact response instead of shaking the whole frame. For a creature, plan head/spine/joints and delayed follow-through; a generated single image alone is not an articulated rig.

## What both source studies showed (sampled)

- **Snake 0–2.4 s:** head approaches a foot; field/foot give the viewer a spatial anchor. A plausible reconstruction would plan head/body paths and contact separately, not just zoom the photograph.
- **Snake 36–40.3 s:** jaw pose changes and composition becomes closer. Recommend jaw/spine and contact controls; whether source used a real lens move/rig is not known.
- **Snake 62–65.5 s:** clock components change position. Use separate pivots/stagger for a new version; do not confuse a proxy with the creator's exact keyframes.
- **CO 33.5–36.5 s:** pieces appear to fall into a brazier and glow emerges. Plan object trajectories/impact separately from a glow ramp.
- **CO 47–51 s:** explanatory spheres/prop and background change. Maintain a shared prop identity across transition, separate object path from camera.
- **CO 90.5–94 s:** arm/hand reach and fall. Plan shoulder/elbow/wrist and contact, with any camera pull separate.

For all 7 snake and 8 CO selected sequences see `../reference-study/02-MOTION-FORENSICS.md` and `../reference-study/analysis/motion-strips/`. Strips sample selected frames, not every instant or the source's actual production rigs.

## Timing and easing

Use an agreed fps and one absolute timeline. For an integer fps, time `t` maps approximately to `round(t × fps)`; use frame interval `[start_frame, end_frame_exclusive)` with frame zero as the first frame. A 6-second timeline at 60 fps has frames 0–359, end frame exclusive 360. Rounding is done consistently from absolute cue times. Human voice waveform, not guessed line length, sets final narration sync.

Proposed starting curves, **not recovered settings**:

- camera slow push/settle: `smoothstep(u) = 3u² - 2u³`;
- label entry: `ease_out_cubic(u) = 1 - (1-u)^3`, then a readable hold;
- constant graphic travel: linear; deliberate no change: hold;
- dropping object: model gravity/collision rather than generic ease-in-out;
- arm or snake: independent joints plus delayed follow-through appropriate to weight/path;
- motion blur: only when justified by actual movement/transition; don't destroy text readability.

For numeric tracks used by the included tool, `u = (frame - start) / (end_exclusive - start - 1)` for a segment longer than one frame; first and last included frames take the specified endpoint values. A one-frame segment or `hold` needs equal start/end. A track may be undefined outside an authored segment; a blank is **not** automatically a hold. Fractional-rate sources require timebase-aware tooling; the provided expander accepts integer FPS only.

## Copy-ready motion brief

> Shot [ID] lasts [START–END] at [FPS]. Show [SUBJECT/PROP] beginning [POSE/POSITION]. From [TIME] move [INDEPENDENT PART] along [PATH] with [EASING/WEIGHT] toward [TARGET]. At [TIME] make [CONTACT], then [REACTION/FOLLOW-THROUGH], finishing at [FINAL POSE] and holding [DURATION]. Camera separately [START → END/TARGET or HOLD]. Secondary [EFFECTS]; editable caption [ENTRY/HOLD/EXIT]; sound [CUE]. Transition [ANCHOR/DIRECTION] into [NEXT SHOT STATE]. Preserve [IDENTITY/AXIS]. No random whole-frame shake, unplanned intersections or duplicate objects.

This is a plan; actual movement requires a capable video/animation/compositing or 3D tool and assets. If the user's chosen tool cannot control these tracks separately, say so and use an available approximation only with that limitation disclosed.

---

## Living Frame Micro-Motion Checklist (60 FPS Channel Standard)

- **Always add continuous secondary life inside every shot:** even when primary cutouts finish landing, keep subtle `breathe()` body/curtain motion, `wobbleNeedle()` analog tremble, `heartbeat()` lub-dub pulses, ember glow flicker, floating dust specks, or sky night-to-dawn lighting shifts running across the full beat.
- **Stage connected worlds side-by-side when traversing a room or exhibit:** pan horizontally across panoramic rooms or multi-panel boards (`whipBlur()`) instead of hard cuts whenever cause -> effect happens in one place.
- **Reveal evidence dynamically (`highlightDraw()`, live pen strokes, `cornerPeel()`, scorch holes, water pour + steam + ash swap)** rather than popping finished annotated screenshots onto screen.
