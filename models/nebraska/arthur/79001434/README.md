---
nrhp_ref: '79001434'
name: Pilgrim Holiness Church
state: nebraska
county: arthur
city: Arthur
address: Off NE 61
gers_id: a4ae5c65-b59e-4558-bff6-d1f744051ca4
overture_version: 2
status: finished
held_reason: null
lon: -101.68855825
lat: 41.5708542
eave_height_m: 4.7
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001434
sculpt: sculpt.py
anchor:
  lon: -101.68855825
  lat: 41.5708542
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000337dc04d106c59c090a4ff4014c944403218c858126c59c0a2e1de4614c94440d9147e5f126c59c03424383f0fc94440da797654106c59c022e758390fc94440337dc04d106c59c090a4ff4014c94440
  bbox:
  - -101.6886214
  - 41.5707771
  - -101.6884951
  - 41.5709313
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001434 — Pilgrim Holiness Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 baled rye-straw church, 1.5 stories, 32x56 ft (9.65x17 m), 2-ft-thick stuccoed straw-bale walls, simple rectangle, small vestibule protruding from south front facade, wooden (shingle) roof re-laid 1976, exterior re-stuccoed/painted white. Photo 1 (south+east) viewed: steep front gable, small louvered cupola/belfry on ridge near front, tall side windows, front windows flanking vestibule.

## Match decision

Chosen named candidate score 48.5, dist 16.5 m, name-sim 1.00, area 177.4 m2, 10.4x17.0 m vs nomination 9.65x17 m. Explicitly reject nearer 77.0 m2 candidate (score 36.3, dist 3.7 m) as too small / ancillary; name+size convergence wins.
Chosen GERS `a4ae5c65-b59e-4558-bff6-d1f744051ca4` v2, score 48.5, dist 16.5 m,
area 177.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-101.68855825, 41.57085420), never the NRHP point
(-101.68881887899994, 41.57076658500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×17.0 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 4.7 m / total 7.9 m from nomination form, story count and
photo proportion. Wall [0.9, 0.87, 0.8, 1], roof [0.42, 0.38, 0.34, 1], accent [0.3, 0.32, 0.34, 1], texture stucco.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge — 79001434

Scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: cupola/belfry is boxy with a tall thin finial, cruder than the small louvered cupola in Photo 1
footprintProblem: none

Independent judge ne1-0 (did not sculpt). Evidence: Section 7 + Photo 1 (south/east); render-79001434.png.
Massing/roof: simple 1.5-story rectangle, steep front gable, protruding south vestibule. Openings: tall side windows in regular rhythm, front windows flanking vestibule, gable window. Features: louvered cupola near front ridge and vestibule door/steps present. Materials: white stucco over straw bale + shingle roof palette correct. Footprint: named candidate 177.4 m2, 10.4x17.0 m vs documented 9.65x17 m; nearer 77 m2 ancillary correctly rejected — identity confident despite 16.5 m point distance.
Regression/detail: windows regular; cupola (not spire) silhouette present; no signage/chimney invented.
