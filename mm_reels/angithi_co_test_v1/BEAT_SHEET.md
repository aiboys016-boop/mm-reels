# Angithi CO Test (10 s) — beat sheet (skill: meanwhile-mayank-style-reels)

Voice: `assets/audio/voiceover.mp3` (`9.792 s`). Word times: `transcript/words.tsv`.
`1080x1920`, **`60 fps`**. Image IDs: `B1..B3` = empty world plates, `P1..P6` = isolated PNG cut-out props & State A/B swaps.
"code" = Anton titles, SVG rainbow fan, SVG analog `O2` gauge (`wobbleNeedle`), CSS embers/smoke wisps, highlighter bar (`highlightDraw`). Zero center `.crease`, zero floating 2D rings.

| # | Time (s) | Spoken | Title L1 / **L2** (colour) | Mode | Set (B) | What moves: cut-out acting & states (beat) | Camera | SFX | Rest box (x, y, w) |
|---|---|---|---|---|---|---|---|---|---|
| A1 | `0.00–1.05` | `Angithi ka dhuan` | `SMOKE GONE` | Exhibit | `B1` (`mustard_paper`) | `P1a` empty brazier drops & bounces -> `6x P2` coal lumps drop staggered onto grate | `look` drift (`1.00->1.04`) | `whoosh_soft` + `metal_click` | `P1`: `220, 740, 640` |
| A2 | `1.05–2.10` | `jaane ke baad bhi,` | `= SAFE?` (gold) | Exhibit | `B1` (`mustard_paper`) | `P1a -> P1b` embers flare glow orange -> smoke wisps fade off; `tearSplit` false-safe card rips | `look` push (`1.22`) -> `whipBlur()` (`1.92`) | `swoosh_light` | `Card`: `260, 1460, 560` |
| B1 | `2.10–3.50` | `laal koyla bina rang-gandh` | `NO COLOUR` / `NO SMELL` (peach) | Mechanism | `B2` (`glowing_coals`) | Warm coals breathe ember flicker; `P3` `C-O` molecule bursts up (`scale + glow`) + SVG rainbow swatch unfolds below | Continuous push (`1.02->1.14`) -> `cornerPeel` (`3.35`) | `boom_low` | `P3`: `300, 620, 480` |
| B2 | `3.50–5.45` | `ki C O gas banata hai,` | `DEADLY GAS` / **`CO`** (coral) | Exhibit | `B1` (`mustard_paper`) | `P3` CO floats + rotates gently (`breathe`); SVG colour wheel crosses out; `fgWipe` dark crimson streak crosses left (`5.25`) | `look` focus shift (`540, 820, 1.15`) -> `fgWipe` | `whoosh_riser` | `Wheel`: `190, 1180, 700` |
| C1 | `5.45–6.65` | `jo hemoglobin ko` | `IN YOUR BLOOD` / `HEMOGLOBIN` (cyan) | Mechanism | `B3` (`bloodstream`) | Floating `P5` RBCs drift & `breathe`; `P4` hemoglobin dock scales up with glowing amber pocket (`rack` bg depth) | Deep dive zoom (`1.25->1.05`) | `riser_clean` | `P4`: `200, 660, 680` |
| C2 | `6.65–10.00` | `200 guna kas ke pakadti hai.` | **`200× TIGHTER`** / `GRIP` (pink) | Mechanism | `B3` (`bloodstream`) | `P3` CO slams onto `P4` golden pocket (`shake()` at `6.85`), knocking `P6` `O2` orbs away; brass `O2` dial (`wobbleNeedle` `"NORMAL"`) + yellow `highlightDraw` proof card swipe at `8.40` | Punch-in (`1.28`) + continuous smooth settle to `10.00 s` | `boom_impact` + `ding_bell` | `Gauge`: `620, 1340, 340` |

**Check before render:**
- [x] `3` clean Empty Worlds (`B1..B3`), `>= 70%` isolated PNG cutouts + `P1a -> P1b` State swap (NO photo slideshow).
- [x] Zero gap `> 1.5 s` without physical action (`breathe()`, `wobbleNeedle()`, ember glow, drifting RBCs).
- [x] `5+` distinct transitions/moves: `drop`, `tearSplit`, `whipBlur`, `cornerPeel`, `fgWipe`, `shake`, `wobbleNeedle`, `highlightDraw`.
- [x] Top 30% clean dark headroom for Anton titles; bottom boxes non-overlapping; NO center `.crease`, NO 2D rings.
