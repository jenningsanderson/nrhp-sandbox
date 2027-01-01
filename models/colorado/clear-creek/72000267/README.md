---
nrhp_ref: 72000267
name: Hamill House
state: colorado
county: clear-creek
city: Georgetown
address: Argentine and 3rd Sts.
gers_id: 30778567-b4a2-4efd-b096-0d75a521b4a3
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.69872471875
lat: 39.704870825
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000267
sculpt: sculpt.py
anchor:
  lon: -105.69872471875
  lat: 39.704870825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000d2d96e27b66c5ac0b4d194f837da43401a44b5d2b56c5ac0a1bc8fa339da43406d286b8ab66c5ac083d1f6f939da434073897ec8b66c5ac0be45cc913ada43408a839554b76c5ac07db262b83ada4340f0ece181b76c5ac07d282c4c3ada4340f5bd86e0b86c5ac04729d7ca3ada4340dd7bb8e4b86c5ac0ffeca2433bda43400c9ef820ba6c5ac0e7621dd83bda434029cb10c7ba6c5ac06cc3729538da43407de6ac4fb96c5ac0c0db72e437da434013921678b86c5ac0674ef27e37da43407e8d2441b86c5ac0ad84ee9238da4340b430557ab76c5ac090b3fa3438da434031f378b5b76c5ac00289810937da43404fb39b74b66c5ac0f093597336da4340d2d96e27b66c5ac0b4d194f837da4340
  bbox:
  - -105.6989
  - 39.7047867
  - -105.6985976
  - 39.7049513
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000267 — Hamill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; house bay window. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The Hamill House is a 2^ story wood building constructed on a stone foundation. The steep, gabled, wood shingle roof is dotted intermittently with gabled roof dormers and brick chimneys. The steep, pointed gabled roof and the center front lancet window, divided by simple wood tracery into twin arches, are each reminiscent of the Early Gothic Revival style. The present owners plan to restore oo the porch to its original design and more graceful proportions. The back and side porches are of more delicate proportions and repeat the cornice and frieze motif utilized to accent the oriel and bay windows. ' Two Chateauesque stone buildings stand at the rear of the property.

## Match decision

Chosen GERS `30778567-b4a2-4efd-b096-0d75a521b4a3` v3, score 46.3, dist 13.0 m,
area 251 m², sources OpenStreetMap, Microsoft ML Buildings. score 46.3 dist 13.0m area 251m2 margin 14.0.
Anchor = footprint ring vertex-mean (-105.69872471875, 39.704870825), never the NRHP point [-105.69904198999996, 39.70481013300008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.6×21.5 m block on footprint axes
   (u at 72.9°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 3 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; house bay window.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 72000267 Hamill House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/4/3.5 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: steep pointed gables, dormers, oriel/bay windows and porches barely read
footprintProblem: none
