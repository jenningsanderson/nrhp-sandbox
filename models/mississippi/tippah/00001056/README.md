---
nrhp_ref: '00001056'
name: US Post Office, Old--Ripley
state: mississippi
county: tippah
city: Ripley
address: 301 N. Main St.
gers_id: a2aacbc6-77b3-4d56-ad7b-e539464449ac
overture_version: 4
status: finished
held_reason: null
lon: -88.94941725
lat: 34.731897875
eave_height_m: 6.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001056
sculpt: sculpt.py
anchor:
  lon: -88.94941725
  lat: 34.731897875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ef37da71c33c56c01f82aad1ab5d41402cb81ff0c03c56c0f0fd0ddaab5d4140fd3383f8c03c56c08d25ac8db15d414078edd286c33c56c0bda94885b15d414078edd286c33c56c0cf488446b05d4140a1664815c53c56c0ffcc203eb05d4140a1664815c53c56c08313d1afad5d4140ef37da71c33c56c08313d1afad5d4140ef37da71c33c56c01f82aad1ab5d4140
  bbox:
  - -88.949529
  - 34.731806
  - -88.949276
  - 34.731981
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001056 — US Post Office, Old--Ripley

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1938 brick Colonial Revival post office, 1 story over raised basement, flat built-up roof behind brick parapet with limestone coping (Section 7).
- East street facade 5 bays window-window-door-window-window, 8/12 sash, limestone lintels/sills, central door with fluted pilasters, 7-light transom, dentil cornice, limestone steps, cast-iron railings.
- Rear (west) mailing vestibule/platform projection in footprint; English bond brick; photos confirm front, side and rear loading canopy/chimney.

## Match decision

- GERS `a2aacbc6-77b3-4d56-ad7b-e539464449ac` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 38.8, dist 1.2 m,
  area 350.5 m2, ML height None).
- score 38.8, dist 1.2 m, area 350.5 m2, margin 11.8 over 116.9 m2 neighbour; footprint main block plus west rear platform matches Section 7.
- Anchor (-88.94941725, 34.73189788) = footprint ring vertex-mean;
  NRHP point [-88.94945362399994, 34.73185205600004] not used as origin.
- Flags: score>=34 with margin.

## Model

- Frame: u south along east facade, v east (front +v); main block v -1.5..12.9, rear mailing platform to v -10.2.
- Eave 6.2 m, total 6.8 m — 1 story over raised basement, flat roof behind parapet; height from photo proportion.
- Palette: wall [0.55, 0.32, 0.24, 1], roof [0.28, 0.27, 0.26, 1], accent [0.85, 0.82, 0.72, 1],
  texture brick.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.
