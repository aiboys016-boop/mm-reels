# Advanced Visual & Animation Production Rules

Pure execution rules for building high-motion (`median/2s >= 9.5`, `0%` still) tactile 3D-studio explainer reels.

---

## 1. Wide-Canvas Spatial Panning (Connect Cause & Effect)
- Instead of hard-cutting to a new screen every 3 s, place connected parts side-by-side on one wide stage (e.g. `2160px` or `3240px` wide) and **pan smoothly** across them with `look()` or `follow()`.
- Keep the connecting bridge (nerve, tube, bone, arrow) physically touching across the pan so the viewer sees one continuous world.

## 2. 250 ms Sequential Micro-Highlights
- When explaining a multi-part mechanism, light up sub-parts one by one every **0.25 s** (`Part 1 -> Part 2 -> Part 3`):
  - Pop a crisp number/label (`1`, `2`, `3`)
  - Pulse a subtle glow or brightness boost on that part
  - Emit a `1–3 px` concentric ripple ring (`scale: 0.7 -> 1.4, opacity: 0.9 -> 0`)

## 3. Match-Cut + Rack Focus (`blur(4px) -> 0px`)
- Keep the hero object at the **exact same screen coordinates** across a background cut.
- Start newly revealed attached/background parts at `filter: blur(4px)` and snap sharp (`blur(0px)` in `0.25 s`) using `rack()` as the camera pulls back to reveal context.

## 4. State-Swap Transformations (`State A -> State B`)
- Never rely on sliding static PNGs alone. Every key prop should physically transform:
  - Example pairs: `rusty` -> `clean` (with flaking particles), `open hand` -> `muscle cutaway` -> `fist`, `healthy cell` -> `damaged grey cell`, `dry cartilage` -> `hydrated cartilage`.
- Align `State A` and `State B` pixel-for-pixel before stacking.

## 5. Everyday Metaphor & Scale Props
- Pair abstract anatomy or numbers with real-world physical objects for instant intuition:
  - Scale anchor (e.g. a pencil beside a tiny wire)
  - Shape metaphor (e.g. a snail shell beside a cochlea)
  - Interaction tool (e.g. tweezers poking a cell, shoes with luggage tags for age/time)

## 6. Bookend Storytelling & Zero Dead Frames
- Open (`0–5 s`) with an unresolved human moment and return to the exact same room resolved (`80–90 s` / closing beat).
- Never leave a frame still during title holds: keep concentric rings, bubbles, particles (`depth()` parallax), or subtle hand/camera motion running continuously.
- Keep Hinglish in voiceover, and keep on-screen Anton titles to **1–3 punchy words** for 0.3 s readability. Clear the title `0.12 s` before a pan or cut.

---

## 7. Millisecond Transition & Micro-Animation Recipes
- **Foreground Whip-Wipe (`~0.25 s`):** Whip a softly blurred foreground shoulder/object across the frame (`x: 1200 -> -1200, filter: blur(18px)`) to bridge two angles in the same scene without a jarring hard cut.
- **Radial Zoom-Through (`~0.60 s`):** Push camera scale steeply (`1.0 -> 3.8`) into the target center with brief motion blur (`blur(0px -> 8px)`), cutting seamlessly into the interior tunnel/macro world (`scale: 1.3 -> 1.0`).
- **Continuous Act Continuity (`6–14 s` per world):** Hold one coherent spatial world for 6–14 s using pans, foreground wipes, and pose swaps rather than cutting every 2 s.
- **Clatter & Shockwave Drop:** Drop a real prop onto a floor/table and fire `2–3` expanding `3–5 px` white/amber floor rings (`0.25 s` apart) on impact.
- **Limb / Posture State-Swap:** Pair action poses (`arms down -> arms raised`, `head back -> head turned`, `relaxed -> clenched`) aligned on the same background to show human reaction without video footage.
- **Live Data Cards & Luggage Tags:** Attach physical paper luggage tags (`3½ YEARS`, `7+ YEARS`) onto real objects and pair them with cream waveform/ECG strips that `draw()` live beneath.
- **Nerve / Signal Path Growth:** Animate vector fiber paths (`draw()`, `0.6–1.0 s`) growing directly out of 3D cellular cutouts while glowing pulses travel along them.

---

## 8. `bvPhAzbTDfI` & `jrOnNWELZQA` Frame-by-Frame Code Blueprint (`60 fps`)
- **Multi-State Prop Chains (3–4 States on One Object):** Animate the same container across physical phases instead of static swaps (`empty pot` → coal pieces `drop()` in → glowing orange embers ramp → steel lota hand pours water → steam wisps + cold ash cutout).
- **Ragged Paper Card Tearing (`tearSplit`):** Duplicate a card into `.tear-l` and `.tear-r` with matching jagged `clip-path: polygon(...)` edges; snap them apart (`rotation: -7 / +7`, `x: -60 / +60`) on myth-bust beats (`"BOTH ARE WRONG"`).
- **Connected Room Travel (`whipBlur`):** Build one oversized room/bedroom stage (`2160px+`) and sweep camera with temporary `blur(12px)` mid-pan from subject → floor object instead of cutting to a separate photo.
- **Day-to-Night Lighting & Dawn Shifts:** Keep one room plate and layer color/darkness overlays + window sunlight masks to cycle `warm lamp` → `indigo night` → `cold dawn` while props swap to cold ash.
- **Real Interactive Hand Acting:** Separate arm/hand cutouts reach in to slide a door bolt, lift a pot handle, pour water, or tap a `"FOLLOW" → "FOLLOWING ✓"` UI button.
- **Built-in HTML/SVG Hardware & Metaphors:** Analog O2 gauge needles (`needle()`), rainbow color-wheel fan fold-outs, `|<-- 30 CM -->| ` dimension lines, architectural SVG floorplans, wooden stacking cubes beside counters, pulsing organ vessels that dim on deprivation, POV eyelid close (`clip-path: inset(45% 0)`), and phone family-chat mockups.
- **60 FPS Cloud Render:** Both benchmark channels run at **`60 fps`** so fast 250 ms whip-pans and falling pieces look silky-smooth (set default `fps: 60` on `.github/workflows/render-reel.yml`).

