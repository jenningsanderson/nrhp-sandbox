---
nrhp_ref: 93000201
name: Peck House
state: colorado
county: clear-creek
city: Empire
address: 83 Sunny Ave.
gers_id: 46818dba-c786-4591-8325-417e57e2d53b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.68339166666668
lat: 39.762751083333335
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000201
sculpt: sculpt.py
anchor:
  lon: -105.68339166666668
  lat: 39.762751083333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b7c13f5bbd6b5ac02b9db415a0e14340cf90e0fcbc6b5ac0f6e51604a0e14340f9f884ecbc6b5ac03dc0eecfa0e143400b22f719bc6b5ac0e99381a8a0e143403b4a6fc9bb6b5ac06a1e7695a4e1434010525cfabc6b5ac088c157cfa4e14340b7c13f5bbd6b5ac02b9db415a0e14340
  bbox:
  - -105.6834324
  - 39.7626958
  - -105.6833366
  - 39.7628421
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000201 — Peck House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; long house/hotel porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Some areas of the site have been graded and store terrace walls built. The original house is a two-story, four room structure with front gable. This section is a two-story, frame building with a rectangular plan, side gables, and a large veranda along the south and east sides. There is a random rubble stone foundation under the entire building, and the roof is now covered with asphalt shingles. It is an end-gabled structure built with vertical board siding and a wood shingle roof. Original 1862 House: This is a small two-story, front gabled, rectangular structure 15 feet by approximately 30 feet.

## Match decision

Chosen GERS `46818dba-c786-4591-8325-417e57e2d53b` v4, score 16.1, dist 23.9 m,
area 89 m², sources Microsoft ML Buildings. score 16.1 dist 23.9m area 89m2 margin 7.4.
Anchor = footprint ring vertex-mean (-105.68339166666668, 39.762751083333335), never the NRHP point [-105.68370125999996, 39.76263921700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.1×5.9 m block on footprint axes
   (u at 82.9°, front at +v), gable roof per nomination/photo.
2. Openings/features: 4 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; long house/hotel porch.

Heights eave 6.8 m / total 8.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.85, 0.8, 0.7, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 93000201 Peck House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3.5/2.5 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: long veranda-fronted house/hotel complex reduced to narrow plain block on small footprint
footprintProblem: too-small
