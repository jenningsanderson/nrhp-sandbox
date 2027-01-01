---
nrhp_ref: '88001392'
name: Ash Creek School
state: oklahoma
county: latimer
city: Wilburton
address: Off Ash Creek Rd.
gers_id: c5cf6b63-1190-44ee-81cc-59a3c8edac1d
overture_version: 4
status: finished
held_reason: null
lon: -95.38784
lat: 35.011755
eave_height_m: 3.5
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001392
sculpt: sculpt.py
anchor:
  lon: -95.38784
  lat: 35.011755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ed8acf53d3d857c0ede75e718281414017218667d3d857c0fa111a1c80814140a7406667d1d857c095a8cdee7f8141407daaaf53d1d857c0887e124482814140ed8acf53d3d857c0ede75e7182814140
  bbox:
  - -95.387903
  - 35.011717
  - -95.387776
  - 35.011793
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001392 — Ash Creek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed: 1936 WPA Ash Creek one-room school, single-story rectangular 33x22ft cut/coursed native sandstone crude masonry, front door recessed behind archway covered small porch, wood sash windows concrete sills reaching eaves (tall side windows photo), gable roof, chimney photo.

## Match decision

Chosen GERS `c5cf6b63-1190-44ee-81cc-59a3c8edac1d` v4, score 90.0, dist 0.0 m,
area 88 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
score 90.0 point-in-footprint dist 0.0m area 87.9m2 margin 90.0; footprint 11.2x7.9m vs documented 10.1x6.7m - good fit. Anchor = footprint ring vertex-mean (-95.387840, 35.011755), never the NRHP point
(-95.38787223099996, 35.01176744800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-5.6,5.6]
   v[-3.9,3.9], u at -3.1°,
   eave 3.5 m / total 5.6 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.58, 0.5, 0.42, 1] roof [0.45, 0.44, 0.42, 1] accent [0.85, 0.82, 0.75, 1],
   texture stone.

Gaps/inference: awaiting independent judge. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 88001392 Ash Creek School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed: 1936 WPA Ash Creek one-room school, single-story rectangular 33x22ft cut/coursed native sandstone crude masonry, front door recessed behind archway covered small porch, wood sash windows concrete sills reaching eaves (tall side windows photo), gable roof, chimney photo. Model: 1. Massing: footprint-rooted rect u[-5.6,5.6] v[-3.9,3.9], u at -3.1°, eave 3.5 m / total 5.6 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 90.0, dist 0.0 m, area 88 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. score 90.0 point-in-footprint dist 0.0m area 87.9m2 margin 90.0; footprint 11.2x7.9m vs documented 10.1x6.7m - good fit. Anchor = footprint ring vertex-mean (-95.387840, 35.011755), neve Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
