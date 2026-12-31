---
nrhp_ref: '100005035'
name: Simmons House
state: mississippi
county: yalobusha
city: Water Valley
address: 120 McLarty Cir.
gers_id: 592077e5-35f7-402b-9162-e02d45530a0e
overture_version: 4
status: finished
held_reason: null
lon: -89.63124575
lat: 34.14730175
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005035
sculpt: sculpt.py
anchor:
  lon: -89.63124575
  lat: 34.14730175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000019af7955676856c00c3d62f4dc124140016dab59676856c0fb05bb61db1241400c01c0b1676856c0cb811e6adb124140c53a55be676856c0f7b0170ad8124140f6402b30646856c015cac2d7d71241403e079623646856c025cd1fd3da124140fbc9181f666856c096404aecda12414043908312666856c06b459be3dc12414019af7955676856c00c3d62f4dc124140
  bbox:
  - -89.631332
  - 34.147212
  - -89.631112
  - 34.147368
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005035 — Simmons House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- NPS nomination not digitized (placeholder PDFs); substitute nomination from MDAH (apps.mdah.ms.gov/nom/prop/30754.pdf) read instead, labelled honestly.
- Built about 1870, Greco-Italianate: 2-story clapboard I-house facing west, 3x1 bay, side-gabled asphalt roof, bracketed frieze, incomplete cornice returns, 2-story pedimented tetrastyle portico with paneled octagonal columns, upper door to cantilevered balcony with jigsaw balustrade (MDAH Section 7).
- Paired floor-length 1/1 windows flanking center entry both floors, sidelights/transom; gable-end paired windows and jigsaw ventilators; 2-story gable-roofed rear (east) wing with 6/6 windows, recessed double-tier north porch, attached 1-story brick kitchen at east end, enclosed c.1950 south porch; brick piers; chimneys removed above roof. 3 contributing buildings - house modelled, 2 outbuildings flagged.

## Match decision

- GERS `592077e5-35f7-402b-9162-e02d45530a0e` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 120.0, dist 0.0 m,
  area 251.2 m2, ML height 4.824514389038086).
- score 120, NRHP point in footprint with polygon overlap, area 251.2 m2. Outline fits west main block plus rear wing east on south side. Wikipedia coordinates about 85 m off; NRHP point in footprint is correct.
- Anchor (-89.63124575, 34.14730175) = footprint ring vertex-mean;
  NRHP point [-89.63114777492014, 34.14729054035508] not used as origin.
- Flags: score>=34 with margin, nps-not-digitized-mdah-substitute, complex-outbuildings-flagged.

## Model

- Frame: u north along west front, v west (front +v); rear wing east (v to -12.3) on south (u<0) side.
- Eave 7.6 m, total 10.2 m — 2-story I-house, side-gabled; footprint height 4.82 m is ML partial, photo/nomination proportion used.
- Palette: wall [0.92, 0.9, 0.84, 1], roof [0.3, 0.29, 0.28, 1], accent [0.25, 0.35, 0.4, 1],
  texture clapboard.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/4/3/3/3 = 3.20 HELD, footprintProblem none (see `JUDGE.md`). Largest-discrepancy fix: Main block and rear wing narrowed to footprint proportions; north double-tier porch and south enclosed porch added; kitchen walls brick-toned; portico columns equally spaced, balcony centred; gable ventilators as discs.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
