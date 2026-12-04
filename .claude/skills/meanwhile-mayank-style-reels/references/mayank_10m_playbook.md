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
- **Real Interactive Hand Acting:** Separate arm/hand cutouts reach in to slide a door bolt, lift a pot handle, pour water, write in a notebook, or tap a `"FOLLOW" → "FOLLOWING ✓"` UI button.
- **Built-in HTML/SVG Hardware & Metaphors:** Analog O2 gauge needles (`needle()`), rainbow color-wheel fan fold-outs, `|<-- 30 CM -->| ` dimension lines, architectural SVG floorplans, wooden stacking cubes beside counters, pulsing organ vessels that dim on deprivation, POV eyelid close (`clip-path: inset(45% 0)`), and phone family-chat mockups.
- **60 FPS Cloud Render:** Target **`60 fps`** so fast 250 ms whip-pans, flips, and falling pieces look silky-smooth (set default `fps: 60` on `.github/workflows/render-reel.yml`).

---

## 9. Third Channel Master Comparison & `FtrB5p258k0` Techniques (Sleep Deprivation, 115.5 s)

Comparing **all 3 real channel videos side-by-side** (`bvPhAzbTDfI` 131 s CO Incident, `jrOnNWELZQA` 96 s Cauliflower Myth-Buster, `FtrB5p258k0` 115.5 s Randy Gardner Sleep):

1. **Unified Channel Script Rhythm (`~2.8 words/sec`):**
   - `bvPhAzbTDfI`: Cold Shock Incident -> Exact Date/Place (`14 Jan 2024`) -> Myth Tear -> Biological Chain (`200x`) -> Institutional Stat (`AIIMS 95%`) + Repeat Case -> Prevention -> Family Share CTA.
   - `jrOnNWELZQA`: Contrarian Food Claim -> *"Step-by-step..." + Early Follow button (`9 s`)* -> Anatomy -> Pest Citation (`Univ. of Minnesota`) -> Verdict (`NAHI`) -> Scarier Brain-Worm Escalation -> Agency Distinction (`CDC`) -> Kitchen Protocol + Final Verdict.
   - `FtrB5p258k0`: Extreme Personal Question (`"Kitne din bina soye?"`) -> `2026 -> 1964` Historical Case (`Randy, 17`) + Open Loop (`11ve din kya hua?`) -> **Delayed Mechanism FIRST (`Adenosine -> Coffee Masks It -> Repair/Immunity -> Sleep Debt Risks`)** -> Chronological Escalation (`Day 1–3 -> Day 4 Hallucinations -> Day 5 Forest Portal -> Day 11 Stuck at 65 -> 15hr Sleep`) -> `Microsleep` + Rat Proof (`Week 2->3 Dead`) + Guinness Record Padlock + Rare Genetic Constellation -> POV Bed Bookend Loop + Comment Question CTA.
2. **Additional High-Retention Visual Moves Confirmed in `FtrB5p258k0`:**
   - **Diagonal Corner Page Peel (`cornerPeel()`):** At `4.25 s`, the bottom-right corner of 2026's night bedroom peels diagonally up-left to reveal 1964 Randy's desk — clean, tactile paper transition between timelines.
   - **Gear-Driven Scoreboard & Day Flip (`stepFlip()`):** Teal brass mechanical counter with spinning gears flips `100 -> 93 -> 72 -> 65` with `-7` badge, then camera punches in hard on `65` (`STUCK AT 65`).
   - **Weekly Battery Pill Strip (`M-T-W-T-F-S-S`):** Vertical rounded bars filling/draining beside an analog clock show daily sleep debt concretely.
   - **Shadow-to-Silhouette Morph & Heal Wipe:** Streetlight casts a straight sign shadow that morphs into a walking black silhouette (`State A -> B` hallucination); knee wound bandaged/raw wipes cleanly to healed skin (`Body Repairs`).
   - **Metaphor Prop Combos (Zero Abstract Slides):** File drawer tidy (Memories Saved) -> spilled crooked cards (Focus Weaker); Thermometer red mercury shake + popping blue tissues (Sick More Often); Green leather belt + white sugar cube stack + beating heart over ECG wave (Obesity / Diabetes / Heart).
   - **Paper Scorch Burn Reveals:** Morning kitchen scene develops jagged toasted scorch holes eating into breakfast props while title says `EYES OPEN... NOBODY HOME / ASLEEP WHILE AWAKE`.
   - **Rubber Stamp + Book Brass Padlock (`RECORD CLOSED`):** Open green *Book of Records* gets slammed by a brown stamp (`LONGEST TIME AWAKE`), closes, and locks shut with a red strap + brass padlock.
   - **Glowing Village Constellation & Bookend Loop:** Night hillside houses connect sequentially via a dashed luminous line (genetic link), ending with overhead spinning ceiling fan tilting straight back into the exact opening **POV bed + curtains** frame.

---

## 10. Real-Time Playback Secrets: "Living Frame" Micro-Motion (Watched Frame-by-Frame in `.mp4`)

Static contact sheets hide the micro-animations that make all 3 channel videos feel 100% alive even when no cut happens:

1. **Zero Dead Frames (Always-On Secondary Life):** Every scene has at least 1 continuous sub-layer loop running across its entire duration:
   - **Chest / Object Breathing (`breathe()`):** Sleeping bodies, bellows, and curtains breathe/sway softly (`1–2% scaleY` or `±3 px` sine cycle, zero distracting bounce).
   - **Window / Ember / Light Drift:** Night sky behind windowpanes smoothly shifts to sunrise dawn (`color/opacity` crossfade); coals ember-flicker + smoke wisps curl up continuously; bokeh light specks rise softly through macroscopic bloodstream/neuron worlds.
   - **Live Needle Jitter & Organ Pulse (`wobbleNeedle()`, `heartbeat()`):** Analog `O2` gauge needles don't lock rigid — they settle with elastic overshoot and continuously tremble `±2–3°`; biological hearts pump in true double-beat `lub-dub` intervals synced to ECG path draws.
   - **Particle Traffic:** Blood cells, oxygen pairs (`cyan`), and `CO` tokens (`black-red`) flow along artery/synapse curves continuously rather than freezing after arrival.
2. **Connected Panoramic Staging (`Horizontal Poster / Room Pan`):**
   - Adjacent shots are laid out on a wide contiguous canvas (e.g., `Father -> Brazier -> Boy` or `Street -> Thermometer -> Locked Latch`, or side-by-side Mustard/Teal/Dark-Grey exhibit boards in `jrOnNWELZQA`).
   - `.cam` pans continuously with short directional motion blur (`whipBlur()`), so the viewer feels the camera physically travelling across one real tabletop studio instead of jumping between disconnected slides.
3. **Interactive Hand + Tool Reveals (Real-Time Proof):**
   - **Highlighter Swipe (`highlightDraw()`):** Pen/highlighter travels left-to-right painting translucent yellow ink over the cited line on paper studies (AIIMS / Univ. of Minnesota) simultaneously as paper stacks pile up.
   - **Live Handwriting + 3D Notebook Flip:** Strokes write sequentially (`stroke-dashoffset`) while spiral pages actually turn (`rotateY`).
   - **Multi-Layer Physical Transformation:** Hand slides iron bolt open (`translateX`), brass pot tilts -> liquid stream fills -> steam puffs rise -> red coals quench into grey ash (`State A -> State B` wet texture + vapor overlay).


