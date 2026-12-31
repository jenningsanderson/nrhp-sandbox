---
nrhp_ref: '83000950'
name: Drane, Col. James, House
state: mississippi
county: choctaw
city: French Camp
address: Natchez Trace Pkwy
gers_id: 995e65f9-79ed-4241-8b17-4828ab6c15e3
overture_version: 4
status: finished
held_reason: null
lon: -89.40064435
lat: 33.2954374
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000950
sculpt: sculpt.py
anchor:
  lon: -89.40064435
  lat: 33.2954374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b72b4f7ba55956c0e921bf23cfa54040e87008b0a35956c091dcf52dcea540402a1e17d5a25956c0ffe153a5d2a54040f9d85da0a45956c058271d9bd3a54040b72b4f7ba55956c0e921bf23cfa54040
  bbox:
  - -89.4007252
  - 33.2953546
  - -89.4005635
  - 33.2955202
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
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

# 83000950 — Drane, Col. James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1846-48 clapboard heavy-timber I-house, central hall/dogtrot breezeway first story, full-width shed-roof front porch on square posts, 1-story shed-roof rear appendage with cabinet rooms and loggia porch (Section 7).
- Moved Aug 1981 to French Camp Academy site; wood-shingle roof. Photos: 5 upper windows, end brick chimneys both gable ends, white clapboard, porch across front; facade view from southwest.

## Match decision

- GERS `995e65f9-79ed-4241-8b17-4828ab6c15e3` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 39.7, dist 0.3 m,
  area 170.0 m2, ML height 4.022976875305176).
- score 39.7, dist 0.3 m, area 170.0 m2, margin 24.8; outline 10.7x15.8 m rotated -18 deg fits I-house plus porch/appendage.
- Anchor (-89.40064435, 33.29543740) = footprint ring vertex-mean;
  NRHP point [-89.40056390699993, 33.29548005600003] not used as origin.
- Flags: score>=34 with margin.

## Model

- Frame: u WSW along front, v SE (front +v, facade view from southwest); outline rotated -18 deg.
- Eave 6.4 m, total 8.6 m — 2-story I-house, wood-shingle roof; photo proportion.
- Palette: wall [0.92, 0.9, 0.84, 1], roof [0.5, 0.42, 0.32, 1], accent [0.35, 0.38, 0.4, 1],
  texture clapboard.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 4/3/3/4/3 = 3.40 HELD, footprintProblem none (see `JUDGE.md`). Largest-discrepancy fix: Rear appendage articulated as cabinet rooms flanking an open central loggia (posts, floor, breezeway door, cabinet windows); porch fascia added so the single-plane shed roofs read clean; lower front windows added.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
