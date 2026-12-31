---
nrhp_ref: '91001894'
name: Covington County Courthouse
state: mississippi
county: covington
city: Collins
address: Dogwood Ave.
gers_id: 2f3a3d2a-fec7-4037-8c51-0b5f568ef903
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.55658508666667
lat: 31.643738793333334
eave_height_m: 11.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001894
sculpt: sculpt.py
anchor:
  lon: -89.55658508666667
  lat: 31.643738793333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000f1a4e0849d6356c02a954b3ed1a43f4002976ce19e6356c04cbbe2f3d4a43f409ccbc3f89f6356c0e38c614ed0a43f400e428a4b9f6356c0fc784375cea43f40de5e2dd29f6356c0966b1b90cea43f40e360808ea06356c0af0f4647cda43f403dc0eecfa06356c0330e3f49cba43f404397cba1a06356c06b33a9fcc6a43f40a1f88c9fa16356c07bdae1afc9a43f40e84592c5a26356c00c4b4dccc4a43f4061e4c0069f6356c047e4bb94baa43f401051966b9b6356c057bc47ecc9a43f4062d68ba19c6356c06116da39cda43f4098d5e0229c6356c0780ab952cfa43f40d906ee409d6356c02905dd5ed2a43f40f1a4e0849d6356c02a954b3ed1a43f40
  bbox:
  - -89.5568098
  - 31.643472
  - -89.5563611
  - 31.6438744
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001894 — Covington County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1907 Classical Revival courthouse, orange brick, limestone/pressed-metal trim, 2.5 stories over rusticated base, central drum (courtroom) between front/rear blocks, hipped asphalt roof throughout (Section 7).
- NE front facade 5-part: 3-bay center with arcaded loggia and balustraded tetrastyle Ionic portico above, bulls-eye attic windows, recessed 1-bay walls, 2-bay end blocks; round-arch lower / rectangular upper 1/1 windows, pilasters, full entablature.
- NW/SE sides: semicircular 7-bay drum; rear SW similar without portico. Photos confirm drum, portico, orange brick.

## Match decision

- GERS `2f3a3d2a-fec7-4037-8c51-0b5f568ef903` (Overture 2026-12-16.0, version 4,
  sources ['OpenStreetMap', 'Microsoft ML Buildings'], score 90.0, dist 0.0 m,
  area 934.6 m2, ML height 8.982978820800781).
- score 90, NRHP point in footprint, area 934.6 m2, 16-vertex H-plan outline with central drum matches Section 7.
- Anchor (-89.55658509, 31.64373879) = footprint ring vertex-mean;
  NRHP point [-89.55660932199999, 31.643718630000023] not used as origin.
- Flags: score>=34 with margin.

## Model

- Frame: u NE (front +u end), v NW; width v -18.8..5.0, drum protrudes NW to v 8.9, portico to u 15.
- Eave 11.0 m, total 13.5 m — 2.5 stories over rusticated base, hipped roof; footprint ML h 8.98, photo proportion.
- Palette: wall [0.68, 0.4, 0.24, 1], roof [0.3, 0.29, 0.28, 1], accent [0.87, 0.84, 0.75, 1],
  texture brick.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 2/3/3/3/2 = 2.60 HELD, footprintProblem wrong-shape (see `JUDGE.md`). Largest-discrepancy fix: Plan rebuilt as H: front/rear end blocks, recessed central block, semicircular drums within the recesses (not full cylinders outside a filled rectangle), each drum with 7 bays of lower-arch/upper windows and hipped cone roof; recessed-bay windows, rear 3-bay centre pilasters and steps; orange brick, dark glass, rusticated base bands per block.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
