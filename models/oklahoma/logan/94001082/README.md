---
nrhp_ref: '94001082'
name: Morris House
state: oklahoma
county: logan
city: Langston
address: 221 Tolson Blvd.
gers_id: eadbc05c-29dc-41f3-8879-54099df6f73b
overture_version: 4
status: finished
held_reason: null
lon: -97.255138
lat: 35.943876
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001082
sculpt: sculpt.py
anchor:
  lon: -97.255138
  lat: 35.943876
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c38f204b555058c0c6a70018cff8414088f37002535058c0b4983336cff84140536ae514535058c082925dc4d2f841408d06955d555058c0ffe153a5d2f84140c38f204b555058c0c6a70018cff84140
  bbox:
  - -97.25521
  - 35.94382
  - -97.255066
  - 35.943932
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

# 94001082 — Morris House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: 1.5-story concrete-block National Folk gable-front house ~28x40ft semi-exposed basement, broken ashlar-faced blocks painted light green, wood-sided gable ends exposed rafter tails, west full-width hipped-roof porch paling skirt plain supports, paired gable windows, north/south two rows windows, no exterior chimney. Photo viewed.

## Match decision

Chosen GERS `eadbc05c-29dc-41f3-8879-54099df6f73b` v4, score 90.0, dist 0.0 m,
area 151 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score 90; footprint includes porch. Anchor = footprint ring vertex-mean (-97.255138, 35.943876), never the NRHP point
(-97.25515474699995, 35.943830794000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×12.1 m block at frame centre (-0.0, 0.0), u at 1°,
   front W, roof gable_u, eave 4.6 m / total 7.4 m.
2. Openings: 3 front bays, 4 side bays, floors [0], window (0.9, 1.6) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.72, 0.76, 0.68, 1] roof [0.25, 0.24, 0.23, 1] accent [0.92, 0.9, 0.84, 1],
   texture stone.

Gaps/inference: porch depth within footprint; blocked windows not distinguished. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94001082 Morris House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: porch depth within footprint
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: 1.5-story concrete-block National Folk gable-front house ~28x40ft semi-exposed basement, broken ashlar-faced blocks painted light green, wood-sided gable ends exposed rafter tails, west full-width hipped-roof porch paling skirt plain supports, paired gable windows, north/south two rows windows, no exterior chimney. Photo viewed. Model: 1. Massing: footprint-rooted 12.7×12.1 m block at frame centre (-0.0, 0.0), u at 1°, front W, roof gable_u, eave 4.6 m / total 7.4 m. 2. Openings: 3 front bays, 4 side bays, floors [0], window (0.9, 1.6) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in scu Match: score 90.0, dist 0.0 m, area 151 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score 90; footprint includes porch. Anchor = footprint ring vertex-mean (-97.255138, 35.943876), never the NRHP point (-97.25515474699995, 35.943830794000064). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
