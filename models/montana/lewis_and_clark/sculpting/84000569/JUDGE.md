# Judge — 84000569 Young Women's Christian Association (Independent)

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 2.5-story earth-tone brick, daylight basement east, inset colonnaded south loggia/terrace, west rectilinear portico with brick columns + balcony, east porch/balcony, simulated quoining, soldier/belt courses, 4/1 sash, gently pitched hip with modillions. Footprint 38.6x16.3 m; candidate 42.4x16.7x13.2 m (west portico beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000569.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000569.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 2.5 / 3.5 / 2.0 / 2.0 / 3.5 (mean 2.70)
  - Final (iteration-4-judge): 3.0 / 3.5 / 3.0 / 3.5 / 3.5 (mean 3.30)
- Largest discrepancy: Earth-tone brick rendered beige; massing read as one giant rectangular slab, loggia/portico/dormers barely readable, belt/soldier courses invisible.
- Fix applied: Stage 4: wall baseColorFactor (earth brick) + light pattern; south loggia colonnade + terrace balustrade, brick portico columns west, accent soldier/belt course bands south. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.30 < 3.5; return for loggia inset/portico/dormer massing separation**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 3.5 / 3.0 / 3.5 / 3.5 (mean 3.30)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Still reads as one long slab under overscaled hip; loggia inset/portico/dormers only fragmentary in iteration-5.
- Verdict: **HELD**
