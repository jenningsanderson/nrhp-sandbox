---
nrhp_ref: '83002113'
name: Coleman, George L., Sr., House
state: oklahoma
county: ottawa
city: Miami
address: 1001 Rockdale St.
gers_id: af957a1b-4227-47db-b183-76af3ad091c1
overture_version: 4
status: finished
held_reason: null
lon: -94.861493
lat: 36.883511
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002113
sculpt: sculpt.py
anchor:
  lon: -94.861493
  lat: 36.883511
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004260e5d022b757c0ae2d3c2f15714240cafb389a23b757c067b5c01e137142407218cc5f21b757c00fd253e41071424061fbc9181fb757c01e6d1cb11671424001a5a14621b757c0a6d425e318714240d120054f21b757c005dd5ed2187142400a83328d26b757c03e3f8c101e7142408099efe027b757c099f221a81a71424053cbd6fa22b757c054e23ac6157142406b274a4222b757c0187c9a93177142409031772d21b757c03c86c77e16714240d106600322b757c05516855d147142404260e5d022b757c0ae2d3c2f15714240
  bbox:
  - -94.861809
  - 36.883328
  - -94.861273
  - 36.88373
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002113 — Coleman, George L., Sr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed: 2.5-story Georgian Revival red-brick mansion, steeply pitched gable roof main ridge N-S, intersecting gables with parapet walls N/S portions, facade 4x 6/6 windows first floor flanking entrance, second floor 4x 6/6 flanking French door to balconet over portico, intersecting wings 3 windows/floor, dormers, flat brick arches/keystones, three corbelled chimney stacks (2 interior, 1 north end wall), courtyard west side oriel/half-round windows.

## Match decision

Chosen GERS `af957a1b-4227-47db-b183-76af3ad091c1` v4, score 90.0, dist 0.0 m,
area 725 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
score 90.0 point-in-footprint, dist 0.0m, area 724.7m2, margin 90.0; footprint L-plan main block + west wing modelled as two blocks, flagged merged wings/courtyard. Anchor = footprint ring vertex-mean (-94.861493, 36.883511), never the NRHP point
(-94.86140677799995, 36.88336154800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-30.7,16.9]
   v[-13.4,9.8], u at -31.8°,
   eave 7.4 m / total 11.2 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.5, 0.27, 0.21, 1] roof [0.34, 0.32, 0.3, 1] accent [0.88, 0.85, 0.78, 1],
   texture brick.

Gaps/inference: awaiting independent judge; L-plan approximated two blocks. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 83002113 Coleman, George L., Sr., House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: L-plan main block + west wing approximated as two blocks; courtyard/oriel detail simplified
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos 1-2 viewed: 2.5-story Georgian Revival red-brick mansion, steeply pitched gable roof main ridge N-S, intersecting gables with parapet walls N/S portions, facade 4x 6/6 windows first floor flanking entrance, second floor 4x 6/6 flanking French door to balconet over portico, intersecting wings 3 windows/floor, dormers, flat brick arches/keystones, three corbelled chimney stacks (2 interior, 1 north e Model: 1. Massing: footprint-rooted rect u[-30.7,16.9] v[-13.4,9.8], u at -31.8°, eave 7.4 m / total 11.2 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering n Match: score 90.0, dist 0.0 m, area 725 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. score 90.0 point-in-footprint, dist 0.0m, area 724.7m2, margin 90.0; footprint L-plan main block + west wing modelled as two blocks, flagged merged wings/courtyard. Anchor = footprint r Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
