---
nrhp_ref: 89000990
name: St. Paul's Church
state: colorado
county: gunnison
city: Marble
address: 123 State St.
gers_id: ecb812e1-4f27-478f-9363-d96a67910cf7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.18922545
lat: 39.0712477375
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000990
sculpt: sculpt.py
anchor:
  lon: -107.18922545
  lat: 39.0712477375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000046afab6e1acc5ac03776e4a32089434032c280ca1dcc5ac04ee6c4c320894340033ee4d21dcc5ac07fb8509e1e894340d993c0e61ccc5ac0af3ced951e894340dfafb8ee1ccc5ac08c3e30911c8943409890c5ec1bcc5ac02703f6871c894340feb4f6e31bcc5ac0ea268cc11e894340816b38761acc5ac09d2d20b41e89434046afab6e1acc5ac03776e4a320894340
  bbox:
  - -107.1893203
  - 39.0711832
  - -107.1891133
  - 39.0713124
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 1.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000990 — St. Paul's Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; steeple tower, gothic windows. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Paul's Church is typical of the nineteenth century, one-story, Gothicstyle churches which can be found in small towns throughout Colorado. Paul's Church was a rectangular, front-gabled chapel. Paul's Church The steeply-pitched, front-gabled portion of the church has clapboard siding. The side-gabled rear addition has board and batten siding. The church has five, narrow, Gothic-arched, stained-glass windows; two on the western elevation; three on the eastern elevation. The front-gabled belfry, which was added in 1911, has shiplap siding and rises up from the top of the vestibule.

## Match decision

Chosen GERS `ecb812e1-4f27-478f-9363-d96a67910cf7` v1, score 4.9, dist 35.1 m,
area 160 m², sources OpenStreetMap. score 4.9 dist 35.1m area 160m2 margin 4.9; WEAK/assumptive match (nearest by far, next candidate 287.1m) flagged held-identity.
Anchor = footprint ring vertex-mean (-107.18922545, 39.0712477375), never the NRHP point [-107.18967474299996, 39.071093854000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.2×11.3 m block on footprint axes
   (u at 178.6°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 4 front bays × 1 stories, gothic openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; steeple tower, gothic windows.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 89000990 St. Paul's Church

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/1.5/4/2.5 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: front belfry tower absent (token cross only); weak 35.1m identity match
footprintProblem: unsure-match
