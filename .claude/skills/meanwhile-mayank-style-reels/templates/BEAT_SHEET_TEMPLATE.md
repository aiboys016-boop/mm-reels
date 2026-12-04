# <Topic> — beat sheet (skill: meanwhile-mayank-style-reels)

Voice: `assets/audio/voiceover.mp3` (<length> s). Word times: `transcript/words.tsv` (`scripts/transcribe.sh`).
1080x1920, **60 fps** (cloud `render-reel.yml`; or 30 fps only for low-heat local drafts).
Image IDs: **B** = empty world / background plate (keep **3–5 worlds**), **P** = isolated PNG cut-out prop (`>= 70%` of shots animate independent cut-outs + State A/B/C swaps, NEVER full-screen photo slideshows). See `IMAGES_NEEDED.md`.
"code" = drawn in HTML/SVG (split-flap counters, evidence cards, red `#E3243B` directional arrows, ticks/crosses, `needle()` gauges, `tearSplit()` halves, atmospheric dust/steam/bubbles — **NO floating 2D SVG circles/rings or center fold crease over 3D renders**).

| # | Time (s) | Spoken | Title L1 / **L2** (colour) | Mode | Set (B) | What moves: cut-out acting & states (beat) | Camera | SFX | Rest box (x, y, w) |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 0.00–1.20 | <first words> | <L1> | Location | B1 | P1a drops & settles on empty world | continuous `look` / drift | whoosh_soft | P1: 110, 980, 620 |
| A2 | 1.20–2.30 | <...> | **<L2>** (gold) | Location | B1 | Hand/agent approaches → strike → `P1a -> P1b` State swap | punch-in + `shake` on "<word>" | boom_low | |
| B1 | 2.30–3.20 | <...> | <L1> | Exhibit | B2 | `whipBlur()` connected transition into dossier/comparison | `whipBlur` | whoosh | P2: 90, 920, 420 |
| … | | | | | | | | | |
| **MUSIC SWITCH** | <t> | <first "fix" words> | | | | dark bed → calm lo-fi (`scripts/music_bed.sh`) | | |

**Title colours:** pink = danger / big number, peach = story / time / place, gold = question / fact,
cyan = science / mechanism, violet = brain / calm, lime = the fix / good news.

**Check before making any image (bvPhAzbTDfI & jrOnNWELZQA 60fps Paper Cutout Standard):**
- [ ] **No photo slideshow:** Every scene keeps an empty world (`B`) + **multiple independent PNG cut-outs (`P`)** acting out approach → contact/strike → `State A -> B -> C` swap → settle (`>= 70%` cut-out props).
- [ ] **No gap over 2 s** without a beat in the lower 70% (`median/2s >= 9.5`, `still = 0%`).
- [ ] **Continuous camera + 5+ move types:** `drift`/`look`, `whipIn`/`whipBlur`, `fgWipe`, `rack`, `shake`, `tearSplit`, zoom-through (cause → effect = travel, hit = shake, how many = stack/pull-back).
- [ ] **Hook:** 3 distinct physical actions in the first 4 s before the question title lands.
- [ ] **Anton Titles:** Top-left safe zone (top 30% quiet), one title pair per phrase, measured with `scripts/fit_titles.py`.
- [ ] **Clean layout:** Separate rest boxes (min 24 px gap), **NO floating 2D SVG circles/stick-lines**, **NO vertical `.crease` line over 3D renders**.
- [ ] **Sourced facts only:** Every number on screen quotes an exact verified source, or omits the source card.
- [ ] **The music switch row** is marked.

**Facts on screen:** <each number, and the source the card will quote word for word>
