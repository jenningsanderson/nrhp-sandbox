---
nrhp_ref: '100001073'
name: Harrison School
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: eb043424-bcc6-463d-b06b-1061b66d26bc
overture_version: 1
status: finished
held_reason: null
lon: -97.88078945000001
lat: 36.4096229
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001073
sculpt: sculpt.py
anchor:
  lon: -97.88078945000001
  lat: 36.4096229
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b9b76cbe5b7858c0e4bed53a7134424021e0b5f0617858c0ae354a4d71344240fe7c00f7617858c0707209d16b3442409654b7c45b7858c0a5fb94be6b344240b9b76cbe5b7858c0e4bed53a71344240
  bbox:
  - -97.8809793
  - 36.4095381
  - -97.8805996
  - 36.4097077
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 100001073 — Harrison School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919-37 two-story red-brick Collegiate Gothic school, flat roof, limestone trim, large bands of classroom windows, two articulated south entries with Tudor-arch stone surrounds and raised steps, parapet with Gothic stone panels. Photos viewed (south elevation, entry, parapet detail). Gymnasium (1979, non-contributing) not modelled.

## Match decision

Chosen GERS `eb043424-bcc6-463d-b06b-1061b66d26bc` v1, score 90.0, dist 0.0 m,
area 627.0 m², sources OpenStreetMap. score 90 point-in-footprint, 627m2, margin over gym footprint west; identity confident.
Anchor = footprint ring vertex-mean (-97.88078945000001, 36.4096229), never the NRHP point [-97.88079070999999, 36.40964889500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 8.6 m / total 9.4 m from nomination form and photo
proportion. Wall [0.55, 0.26, 0.2, 1], roof [0.35, 0.35, 0.36, 1], accent [0.75, 0.72, 0.66, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 100001073 Harrison School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1919-37 two-story red-brick Collegiate Gothic school, flat roof, limestone trim, large bands of classroom windows, two articulated south entries with Tudor-arch stone surrounds and raised steps, parapet with Gothic stone panels. Photos viewed (south elevation, entry, parapet detail). Gymnasium (1979, non-contributing) not modelled. Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 627.0 m², sources OpenStreetMap. score 90 point-in-footprint, 627m2, margin over gym footprint west; identity confident. Anchor = footprint ring vertex-mean (-97.88078945000001, 36.4096229), never the NRHP point [-97.88079070999999, 36.40964889500003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (24 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
