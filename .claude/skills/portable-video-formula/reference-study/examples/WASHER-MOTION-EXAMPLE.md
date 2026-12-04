# Original 6-second motion example: washer on a tray

यह दोनों रेफ़रेंस में से किसी shot का reconstruction या measured creator preset **नहीं** है। यह एक छोटा, original, executable **frame plan** है जो अलग object action और camera movement दिखाता है; इसमें video/model/audio render नहीं किया गया। [180-frame CSV](washer-motion-frameplan.csv) · [generator](washer-motion-frameplan.py)।

## Scene lock

- 9:16 original scene; 30 fps, 6.000 s, frames 0–179; conceptual 3D tray plane z=0 m। Washer radius 0.035 m, thickness 0.004 m, center x=y=0; center resting z=0.002 m।
- A hand holds the washer with **0.5 m clearance** above the tray: center z=0.502 m. Stable virtual camera looks at a fixed scene target. The camera's planned distance reduces 2.400 → 2.280 m over 0–3 s using smoothstep, then holds; this camera trajectory is independent of the washer.
- Frame 0–7: hand supports object. Frame 8 (0.2667 s): fingers open and object releases. Hand moves out without dragging the washer; retain visible support at release.
- Gravity 9.81 m/s²; ideal first impact is at **0.58594 s**, between frames 17 and 18, not at a fabricated integer boundary. Restitution `e=0.22` yields first rebound height ≈0.0242 m. At frame 18 the washer is already rebounding; about frame 22 it is back on the tray. For simplicity the second impact is clamped to rest rather than simulating microscopic bounces.
- Tray's small, damped X rotation is **an artistic planned reaction** (not a full rigid-body simulation). Pivot it under the centered contact point and make washer orientation follow tray rotation after rest, so contact is plausible. Check actual geometry, thickness, support, friction and collisions in the renderer. The CSV has a planned washer X rotation for the resting state.
- Suggested typography: `A SMALL FALL` f0–29; `IMPACT + BOUNCE` f30–89; `WATCH THE MOTION` f90–179. These are new illustrative labels, not words from the references. Suggested audio/contact effects are unrendered and would require listening/review.

## Practical checks

1. Render frames 0–179 at full chosen resolution. Confirm release does not make the washer teleport; joint position and object pivot need coordinated support.
2. Examine consecutive frames 14–24, especially the subframe hit; verify no ground penetration, correct shadow and plausible bounce. Increase sampling/fps if the action is too brief to read; increasing output fps alone will not create better animation.
3. Watch motion at normal speed, not only a contact sheet. Observe hand reaction, tray support and camera path separately; correct the animation/geometry, rerender and listen if sound exists.
4. This CSV is a plan with scalar coordinates, **not a scene, rig, 3D render, full physics simulation or perceptual quality guarantee**. Camera is represented by distance to a fixed look-target; choose actual world-space position/axis in your renderer.

To generate another CSV without overwriting the provided one:

```bash
python examples/washer-motion-frameplan.py --output /path/to/new-plan.csv
```

The script refuses to overwrite an existing output unless `--force` is explicitly supplied. No third-party packages are needed.
