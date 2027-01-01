---
nrhp_ref: 74000575
name: Castle Rock Depot
state: colorado
county: douglas
city: Castle Rock
address: 420 Elbert St.
gers_id: e4bfd966-55b0-4d08-b22b-9ecfc8e9251a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.8623495
lat: 39.3740665
eave_height_m: 4.1
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000575
sculpt: sculpt.py
anchor:
  lon: -104.8623495
  lat: 39.3740665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e7841acf31375ac03e0a325de3af43406fad403e32375ac05e8b7159e0af43408297cfa82f375ac03afd4575dfaf4340fa6ea9392f375ac01b7c0679e2af4340e7841acf31375ac03e0a325de3af4340
  bbox:
  - -104.8624416
  - 39.3740069
  - -104.8622574
  - 39.3741261
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000575 — Castle Rock Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; depot wide eaves brackets. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

It was built of native rhyolite stone, a volcanic rock, quarried within a mile of its original and present location. The walls are of double-stone thickness, cut stone, coursed. Only a few \ stone railroad depots were construct ed by the D & KG (or any of the railroads)..

## Match decision

Chosen GERS `e4bfd966-55b0-4d08-b22b-9ecfc8e9251a` v3, score 90.0, dist 0.0 m,
area 146 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 146m2 margin 62.3.
Anchor = footprint ring vertex-mean (-104.8623495, 39.3740665), never the NRHP point [-104.86238148999996, 39.37406701700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.9×10.4 m block on footprint axes
   (u at 167.5°, front at +v), gable roof per nomination/photo.
2. Openings/features: 4 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch; depot wide eaves brackets.

Heights eave 4.1 m / total 7.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.62, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 74000575 Castle Rock Depot

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2.5/3.5/4.5 = 3.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: wide bracketed eaves and station sign missing; roof too steep, canopy token
footprintProblem: none
