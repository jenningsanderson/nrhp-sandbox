# Judge — 12001086 Huseby, John H,. House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Text-only (photos placeholder in index evidence): 2-story brick, stone basement, NW entry porch + second-story balcony, 13-light fixed window, east three-sided bay basement-to-second-story, modified saltbox roof with copper-shingle front, wood brackets/cornices, segmental arches, sparse west/east windows, south sunroom. Footprint L 14.1x12.8 m; candidate 11.8x16.2x9.2 m (bay/porch north beyond footprint, NW sliver excluded as merged neighbour).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001086.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001086.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 2.5 / 2.5 / 2.5 / 3.0 (mean 2.70)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.0 / 3.5 / 3.0 (mean 3.10)
- Largest discrepancy: Brick rendered beige and merged with brown roof; principal north facade (porch/bay/balcony) faces away in render, visible elevations near-blank; brackets/cornice invisible.
- Fix applied: Stage 4: wall baseColorFactor (brick) + light pattern; bracket row under north cornice, east/west cornice bands, sunroom mullions, accent saltbox ridge line. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.10 < 3.5, text-only; return for principal-facade verification and NW-sliver footprint interpretation review**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 2.5 / 3.0 / 3.5 / 3.0 (mean 3.00)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Principal north porch/bay/balcony/13-light fix faces away and is unverified in iteration-5; visible elevations near-blank, text-only, NW-sliver interpretation unresolved.
- Verdict: **HELD**
