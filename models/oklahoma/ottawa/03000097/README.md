---
nrhp_ref: 03000097
name: Tri-State Zinc and Lead Ore Producers Association Office
state: oklahoma
county: ottawa
city: Picher
address: 508 N. Connell Ave.
gers_id: 13b02cdb-d541-4a3a-853a-6b40cbc6fc06
overture_version: 1
status: finished
held_reason: null
lon: -94.831326
lat: 36.991231
eave_height_m: 3.4
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000097
sculpt: sculpt.py
anchor:
  lon: -94.831326
  lat: 36.991231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006fc1ad1633b557c05cad1397e37e4240d99942e735b557c05cad1397e37e424056d22fb635b557c0715ef7b1dd7e42406fc1ad1633b557c07d96e7c1dd7e42406fc1ad1633b557c05cad1397e37e4240
  bbox:
  - -94.831415
  - 36.991141
  - -94.831243
  - 36.991321
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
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

# 03000097 — Tri-State Zinc and Lead Ore Producers Association Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed: one-story gray wood-sided Bungalow office, asphalt hipped roof (historic zinc), wide boxed eaves, hipped dormers with double triple-pane windows on N/E/S roof slopes, wrap-around porch along facade and south elevation on eight square wood supports, paired 1/1 wood windows with black screens, exterior brick chimney west side, stucco-finished concrete foundation.

## Match decision

Chosen GERS `13b02cdb-d541-4a3a-853a-6b40cbc6fc06` v1, score 90.0, dist 0.0 m,
area 292 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m'].
score 90.0 point-in-footprint, dist 0.0m, area 291.9m2, margin 90.0 (sole candidate); footprint 20.4x15.3m includes porch. Anchor = footprint ring vertex-mean (-94.831326, 36.991231), never the NRHP point
(-94.83127556399995, 36.991177324000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-10.3,10.2]
   v[-7.4,7.9], u at -87.0°,
   eave 3.4 m / total 5.7 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.55, 0.56, 0.55, 1] roof [0.32, 0.3, 0.29, 1] accent [0.12, 0.12, 0.13, 1],
   texture wood.

Gaps/inference: awaiting independent judge; porch extent within footprint inferred from photos. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 03000097 Tri-State Zinc and Lead Ore Producers Association Office
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: porch extent within footprint inferred from photos
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos 1-2 viewed: one-story gray wood-sided Bungalow office, asphalt hipped roof (historic zinc), wide boxed eaves, hipped dormers with double triple-pane windows on N/E/S roof slopes, wrap-around porch along facade and south elevation on eight square wood supports, paired 1/1 wood windows with black screens, exterior brick chimney west side, stucco-finished concrete foundation. Model: 1. Massing: footprint-rooted rect u[-10.3,10.2] v[-7.4,7.9], u at -87.0°, eave 3.4 m / total 5.7 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not Match: score 90.0, dist 0.0 m, area 292 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m']. score 90.0 point-in-footprint, dist 0.0m, area 291.9m2, margin 90.0 (sole candidate); footprint 20.4x15.3m includes porch. Anchor = footprint ring vertex-mean (-94.831326, 36.991231), never the  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
