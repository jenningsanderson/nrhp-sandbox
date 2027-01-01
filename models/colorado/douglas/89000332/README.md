---
nrhp_ref: 89000332
name: Ruth Memorial Methodist Episcopal Church
state: colorado
county: douglas
city: Parker
address: 19670 E. Mainstreet
gers_id: 6d0723bd-31d4-4d89-b321-33d4a97b160e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.760204425
lat: 39.5179944875
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000332
sculpt: sculpt.py
anchor:
  lon: -104.760204425
  lat: 39.5179944875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000009f3c3ada7305ac05ada04734fc243400333f0eda7305ac0ba1050864fc243404b3e7617a8305ac0e41f6c674ec24340273a819fa7305ac0a230de454ec24340b6508df2a7305ac0d31c0f6c4bc24340d59d8257a6305ac01b5943f34ac243403478a922a6305ac056b3733f4cc243404c474ac4a5305ac09ce337e04ec2434009f3c3ada7305ac05ada04734fc24340
  bbox:
  - -104.7602595
  - 39.5179123
  - -104.7601176
  - 39.5180519
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000332 — Ruth Memorial Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; corner steeple tower, gothic window. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The front face displays two lancet style windows with a tudor arch as well as an attached bell tower of pyramidal construction with flared eaves. The eaves of the main gable of the building are of open rake construction. The main entrance to the chapel is located on the north face of the bell tower. The bell tower includes two lancet style windows, one on the west face and one on the south face. Lancet style windows located on ther west and east sides of the chapel, like the ones in the front and on the bell tower, are currently being restored to the original opaque, heavy rippled glass (not stained glass). Concrete entrance steps have recently been replaced with wood, back to original appearance.

## Match decision

Chosen GERS `6d0723bd-31d4-4d89-b321-33d4a97b160e` v2, score 38.1, dist 15.2 m,
area 131 m², sources OpenStreetMap, Microsoft ML Buildings. score 38.1 dist 15.2m area 131m2 margin 4.0.
Anchor = footprint ring vertex-mean (-104.760204425, 39.5179944875), never the NRHP point [-104.75995062699997, 39.517982576000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.4×10.6 m block on footprint axes
   (u at 79.1°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, gothic openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; corner steeple tower, gothic window.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 89000332 Ruth Memorial Methodist Episcopal Church

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/4/4 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: corner pyramidal bell tower reduced to token hip with floating cross; lancets read as diamonds
footprintProblem: none
