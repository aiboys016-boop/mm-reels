# Project brief — Angithi CO Test (10 s)

- Project / deliverable: `mm_reels/angithi_co_test_v1` — 10-second Paper Cutout 60fps HyperFrames test reel + GitHub cloud render.
- Exact script: `"Angithi ka dhuan jaane ke baad bhi, laal koyla bina rang-gandh ki C O gas banata hai, jo hemoglobin ko 200 guna kas ke pakadti hai."` (`26` words, `9.792 s` VO).
- Audience, language & format: General Indian audience, Hinglish narration + crisp English uppercase Anton display titles, `1080x1920` (9:16), **`60 fps`** integer (`[0, 600)` frames = `10.00 s`).
- Narration: `hi-IN-MadhurNeural` (`edge-tts`), `assets/audio/voiceover.mp3`, word boundaries locked in `transcript/words.tsv`.
- Visual modes & assets: `3` empty clean world plates (`B1` library reuse + `B2`/`B3` generated) + `6` independent PNG cutouts (`P1a`/`P1b` aligned stove states, `P2` coal lump, `P3` CO molecule, `P4` hemoglobin dock, `P5`/`P6` library RBC/orb).
- Facts verified: Carbon monoxide is colourless & odourless and binds hemoglobin `~200x` tighter than oxygen (`cdc.gov` / toxicology standard).
- Constraints: `0%` laptop heat via GitHub Actions cloud render (`.github/workflows/render-reel.yml`), zero center `.crease`, zero 2D floating SVG rings, strict Paper Cutout acting + Living-Frame motion.
