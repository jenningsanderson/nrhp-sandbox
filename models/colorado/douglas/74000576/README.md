---
nrhp_ref: 74000576
name: Glen Grove School
state: colorado
county: douglas
city: Palmer Lake
address: N of Palmer Lake off Perry Park Rd.
gers_id: 15dc3f2a-dbd2-491f-a788-6f0a0354bd01
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.95089909166667
lat: 39.26077443333333
eave_height_m: 3.6
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000576
sculpt: sculpt.py
anchor:
  lon: -104.95089909166667
  lat: 39.26077443333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000077dc4b75dc3c5ac027e5a4e661a14340d7129788dc3c5ac027e5a4e661a14340cbf1af8adc3c5ac0e1f65f4260a14340361bd077dc3c5ac0e1f65f4260a14340609a7d79dc3c5ac0945f50f05ea143405b28999cda3c5ac0822271ea5ea143406649809ada3c5ac0f8382e3e60a1434072535e86da3c5ac0f8382e3e60a143407e744584da3c5ac03f2773e261a14340726a6798da3c5ac03f2773e261a1434049ebb996da3c5ac044ca051d63a143404e5d9e73dc3c5ac05607e52263a1434077dc4b75dc3c5ac027e5a4e661a14340
  bbox:
  - -104.9509608
  - 39.2607091
  - -104.9508372
  - 39.2608379
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000576 — Glen Grove School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; one-room school, chimney. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The school building is rectangular in plan with a center door on the gable facade. A brick chimney is mounted on the far gable and the general construction of the building is white clapboard in the plains town tradition.

## Match decision

Chosen GERS `15dc3f2a-dbd2-491f-a788-6f0a0354bd01` v1, score 18.9, dist 21.1 m,
area 144 m², sources Esri Community Maps. score 18.9 dist 21.1m area 144m2 margin 18.9.
Anchor = footprint ring vertex-mean (-104.95089909166667, 39.26077443333333), never the NRHP point [-104.95113862899996, 39.26058235700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.4×13.9 m block on footprint axes
   (u at 179.5°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; one-room school, chimney.

Heights eave 3.6 m / total 7.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.8, 0.75, 0.66, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 74000576 Glen Grove School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/3/3/3.5/3.5 = 3.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: white clapboard gable school present but chimney oversized and footprint large vs photo
footprintProblem: none
