# <Topic> — images to generate (<N> needed)

Before generating anything, generate all images into `<reel>/assets/images_in/` (3D Blender / Octane tactile studio clay-realistic aesthetic matching `guides/01-IMAGE-STYLE.md`).

> **CRITICAL RULES (`bvPhAzbTDfI` & `jrOnNWELZQA` Paper Cutout Standard):**
> 1. **Never generate "baked story scenes"** (no full-screen photos with characters/objects glued onto the room/table that you only zoom in/out on every 2 s).
> 2. **Keep 3–5 clean EMPTY worlds (`B` plates)** and put **>= 70% of your budget into isolated PNG cut-out props (`P`) + aligned State A/B/C variants** so cut-outs physically approach, collide, stack, transform, and react inside HyperFrames (`60 fps`).
> 3. **No baked text, numbers, watermarks, or glowing 2D HUD rings** inside generated images.

**Background Worlds (`B`):** portrait **9:16**, 1080x1920+ (or wide/tall overscan plate for `look()` travel). **Keep the top 30% calm, darker, and empty** (Anton titles sit there). Keep the center stage **completely empty** (moving props go there). Prep with `python scripts/prep_plate.py --all`.

**Cut-Out Props (`P`):** square **1:1**, at least 1024x1024. **ONE object only**, whole, uncropped, centred (~70% fill), on a **plain flat solid neutral grey (`#808080`) or light grey (`#D9D9D9`) studio backdrop**, zero cast wall shadows, even soft studio light matching the scene's angle. Cut with `python scripts/cutout.py IN OUT --check` (add `--mode color` for pale objects/paper sheets) and inspect every `_check.png`.

**Aligned Multi-State Props (`P1a` → `P1b` → `P1c`):** For transformations (healthy → inflamed, closed → open, whole → torn/crushed, night → morning), edit the **exact State A image in-place** ("same object, exact same camera distance, framing, and size as `P1a`, only change `<one change>`") so pixel registration matches across opacity/clip-path/blur swaps.

**Hands / Body Limbs:** separate cut-out props (`an Indian person's hand/forearm doing <action>, wrist entering cleanly from the bottom/right edge of the 1:1 studio frame on flat #808080 grey`).

## Background Worlds (3–5 Empty Plates)
| File name | Prompt |
|---|---|
| `B1_<name>.png` | <Overhead or waist-level uncluttered empty studio desk / room / macro interior, darker quiet top 30% for titles, empty center stage, soft warm directional light, 9:16, zero objects/characters in middle, no text> |

## Reused from the library (no need to generate)
Copied from `.claude/skills/meanwhile-mayank-style-reels/assets/library/` (`CATALOG.md`):

| Used as | Library file |
|---|---|
| <plate for scene A> | `plates/mustard_paper.jpg` |
| <prop> | `props/<file>.png` |

## Isolated Cut-Out Props & State Chains (`>= 70%` of assets)
| File name | Prompt |
|---|---|
| `P1a_<name>_before.png` | <Clean 3D tactile studio render of ONE single <object> alone in frame, uncropped, centered, matching scene angle, on flat solid #808080 grey background, soft studio light, zero cast shadows on backdrop, no text> |
| `P1b_<name>_after.png` | <Edit P1a cleanly: exact same object, camera angle, framing, position, and size as P1a, but now showing <State B change>, on the exact same solid #808080 grey background> |
| `P2_<hand_or_agent>.png` | <Clean 3D studio cut-out of ONE <hand / acting element>, uncropped, wrist/base cleanly isolated on flat solid #808080 grey background, no text> |

## Drawn in code (HTML / SVG / GSAP — zero images needed)
- **Anton Titles:** `#titles` (`92px` cream L1 + `140px` vertical gradient glowing L2)
- **Functional Mechanics:** Physical split-flap counter plates, date plates, pinned serif evidence cards (with `tearSplit()` left/right rip halves), rotating `needle()` gauges/dials, red `#E3243B` directional arrowheads, draw-on green ticks / red crosses (under items, never covering them), atmospheric steam/bubbles/dust particles, vignette & optional 7 notebook holes.
- **Forbidden:** No floating 2D SVG circles/target rings, no stick-figure diagrams, no center vertical `.crease` split over 3D scenes.
