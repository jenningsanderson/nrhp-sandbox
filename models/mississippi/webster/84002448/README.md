---
nrhp_ref: '84002448'
name: Wood Home for Boys
state: mississippi
county: webster
city: Mathiston
address: Horton St.
gers_id: 1cb48de1-4fde-42c2-bd62-43599ad47ce4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.1256168
lat: 33.545026525
eave_height_m: 8.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002448
sculpt: sculpt.py
anchor:
  lon: -89.1256168
  lat: 33.545026525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000215e9d9074856c0024ddfc6c1c5404073710ae1074856c012da722ec5c5404000d52e5c0c4856c0a1664815c5c540408f780d550c4856c0fc19deacc1c540400215e9d9074856c0024ddfc6c1c54040
  bbox:
  - -89.1257544
  - 33.544973
  - -89.1254792
  - 33.54508
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002448 — Wood Home for Boys

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1914 Wood Hall: 2-story brick Italianate vernacular on raised basement, 3x7 bays, originally double-hipped roof modified at east end into 2-story gabled portico (c.1936) with 4 large square columns (Section 7).
- Enclosed sleeping porch with casement ranges, pediment with dentils and circular tracery light, divided brick/concrete stair, segmental arches, belt courses, modillioned cornice, pair of corbeled chimneys, 9/9 tall narrow windows, lunette ventilators in north/south roof planes, pedimented secondary entrance north. Photos: east portico facade, south 7-bay elevation.

## Match decision

- GERS `1cb48de1-4fde-42c2-bd62-43599ad47ce4` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 34.1, dist 5.9 m,
  area 292.9 m2, ML height 5.822728633880615).
- score 34.1, dist 5.9 m, area 292.9 m2, huge margin; outline 25.4x11.5 m rectangle, long axis E-W, main entrance east end.
- Anchor (-89.12561680, 33.54502652) = footprint ring vertex-mean;
  NRHP point [-89.12574930599999, 33.54512977400003] not used as origin.
- Flags: score>=34 with margin.

## Model

- Frame: u south across east front, v east (portico at +v end); long axis E-W, 7-bay south elevation is LF side.
- Eave 8.6 m, total 11.4 m — 2 stories on raised basement, double-hipped roof; photo proportion.
- Palette: wall [0.55, 0.3, 0.22, 1], roof [0.35, 0.34, 0.33, 1], accent [0.85, 0.82, 0.72, 1],
  texture brick.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/3/3/3/4 = 3.20 HELD, footprintProblem none (see `JUDGE.md`). Largest-discrepancy fix: Portico columns slimmed to square piers with open first floor; sleeping porch enclosed behind columns with dark casement range; north pedimented entrance with columns/steps; lunette ventilators; lower belt course, divided stair rails, dark glass.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
