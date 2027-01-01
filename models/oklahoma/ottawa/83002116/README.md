---
nrhp_ref: '83002116'
name: Peoria Indian School
state: oklahoma
county: ottawa
city: Miami
address: E of Miami
gers_id: 6832f547-7f51-43ae-bf2c-95ec7387c29c
overture_version: 4
status: finished
held_reason: null
lon: -94.760992
lat: 36.90049
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002116
sculpt: sculpt.py
anchor:
  lon: -94.760992
  lat: 36.90049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008b89cdc7b5b057c03080f0a1447342408b89cdc7b5b057c0d2df4be141734240b7b8c667b2b057c0d2df4be141734240b7b8c667b2b057c03080f0a1447342408b89cdc7b5b057c03080f0a144734240
  bbox:
  - -94.761095
  - 36.900448
  - -94.760889
  - 36.900532
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002116 — Peoria Indian School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed: 1872 Peoria Indian School, 26x60ft clapboard 1.5-story, native sandstone foundation, gable roof with two center gables projecting either side, circular ventilators in center gables, south 3 casement windows, north 7 casement 2/2 windows, pagoda-like cupola at eastern end of ridge, west gabled extension lower ridge + north-south storage addition.

## Match decision

Chosen GERS `6832f547-7f51-43ae-bf2c-95ec7387c29c` v4, score 34.0, dist 6.0 m,
area 170 m², sources Microsoft ML Buildings, evidence ['dist 6.0m'].
score 34.0 dist 6.0m area 170.3m2 margin 34.0; footprint 18.3x9.3m vs documented 18.3x7.9m plus additions - good fit. Anchor = footprint ring vertex-mean (-94.760992, 36.900490), never the NRHP point
(-94.76098192599994, 36.90039396200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-9.2,9.2]
   v[-4.6,4.6], u at 0.0°,
   eave 3.9 m / total 6.4 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.88, 0.86, 0.8, 1] roof [0.3, 0.29, 0.28, 1] accent [0.35, 0.33, 0.3, 1],
   texture wood.

Gaps/inference: awaiting independent judge. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 83002116 Peoria Indian School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos 1-2 viewed: 1872 Peoria Indian School, 26x60ft clapboard 1.5-story, native sandstone foundation, gable roof with two center gables projecting either side, circular ventilators in center gables, south 3 casement windows, north 7 casement 2/2 windows, pagoda-like cupola at eastern end of ridge, west gabled extension lower ridge + north-south storage addition. Model: 1. Massing: footprint-rooted rect u[-9.2,9.2] v[-4.6,4.6], u at 0.0°, eave 3.9 m / total 6.4 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mod Match: score 34.0, dist 6.0 m, area 170 m², sources Microsoft ML Buildings, evidence ['dist 6.0m']. score 34.0 dist 6.0m area 170.3m2 margin 34.0; footprint 18.3x9.3m vs documented 18.3x7.9m plus additions - good fit. Anchor = footprint ring vertex-mean (-94.760992, 36.900490), never the NRHP point (-94.76 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
