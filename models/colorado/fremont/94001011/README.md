---
nrhp_ref: 94001011
name: Christ Episcopal Church
state: colorado
county: fremont
city: Canon City
address: 802 Harrison Ave.
gers_id: e59c617b-f028-409a-8ebe-6b43f1098d15
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.238148925
lat: 38.444658375
eave_height_m: 3.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001011
sculpt: sculpt.py
anchor:
  lon: -105.238148925
  lat: 38.444658375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000068469ad3404f5ac0072d7f19e7384340df3719b03f4f5ac0f0243328e43843404e79196a394f5ac07c6b161eea384340d6879a8d3a4f5ac09373620fed38434064c680913c4f5ac00b687d25eb384340225bf1683e4f5ac0a348ade6ef384340c1edbf84404f5ac0690822e6ed38434004594fad3e4f5ac0d027f224e938434068469ad3404f5ac0072d7f19e7384340
  bbox:
  - -105.2383317
  - 38.4444628
  - -105.2378793
  - 38.4448212
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001011 — Christ Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; steep gable church, gothic window, cross. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The T-shaped building is comprised of a large, front-gabled, main section with a smaller gabled west wing built in 1902 and a gabled east wing constructed in 1960. The irregularly coursed, rock-faced, ashlar building has a concrete foundation. (The east and south elevations of the east wing are the only exception to the stone wall construction.) The church defies classification from a stylistic standpoint as elements from several styles was used. These two sections represent the original 1902 gabled-L structure. Facing north on Harrison Avenue is the entrance to the church which is marked by the projecting vestibule/narthex with a very low pitched gable roof behind a parapet wall. Three stone steps and a wrought-iron railing lead up to the narthex with its segmentally arched entry.

## Match decision

Chosen GERS `e59c617b-f028-409a-8ebe-6b43f1098d15` v2, score 115.0, dist 0.0 m,
area 703 m², sources OpenStreetMap, Microsoft ML Buildings. score 115.0 dist 0.0m area 703m2 margin 93.9.
Anchor = footprint ring vertex-mean (-105.238148925, 38.444658375), never the NRHP point [-105.23820725999997, 38.44463195000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.0×23.4 m block on footprint axes
   (u at 31.1°, front at +v), gable roof per nomination/photo.
2. Openings/features: 9 front bays × 1 stories, gothic openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; steep gable church, gothic window, cross.

Heights eave 3.6 m / total 11.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.62, 0.56, 0.48, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 94001011 Christ Episcopal Church

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2/1.5/3.5/2.5 = 2.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: T-shaped stone church with Gothic front window collapsed into huge gable block with floating cross
footprintProblem: too-big
