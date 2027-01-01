---
nrhp_ref: 09000490
name: Little Buckaroo Ranch Barn
state: colorado
county: grand
city: Grand Lake
address: 20631 Trail Ridge Rd., Rocky Mountain National Park
gers_id: 6173ae9c-1871-45e0-a2cf-dba68465f267
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.859707825
lat: 40.328397925
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000490
sculpt: sculpt.py
anchor:
  lon: -105.859707825
  lat: 40.328397925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b1e0c8604775ac020008283072a4440397cd28904775ac01e98ed540a2a4440a312e85d06775ac01893fe5e0a2a44408cd0196206775ac0afba698e072a44401b1e0c8604775ac020008283072a4440
  bbox:
  - -105.8597646
  - 40.3283543
  - -105.8596511
  - 40.3284415
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000490 — Little Buckaroo Ranch Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); weak/assumptive match identity. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

DESCRIPTION The Little Buckaroo Ranch Barn is a small one-and-one-half story barn located in an open meadow surrounded by mountains on the western side of the Continental Divide within the boundary of Rocky Mountain National Park. Constructed in 1942, the barn is a local adaptation of a type of barn found in southern Louisiana and is characterized by its square plan, monitor roof and rustic log slab siding. Facing south, the barn sits at an elevation of approximately 8,760 feet on the western slope of the Continental Divide. The barn is square in plan, measuring approximately 28-and-one-half feet by 28-and-one-half feet. 1 The wood frame construction consists of vertical board planks covered with log slabs, milled only on the interior. The bark remains on the outside of the log slabs, particularly in less exposed areas such as under the eaves and on the north elevation of the barn.

## Match decision

Chosen GERS `6173ae9c-1871-45e0-a2cf-dba68465f267` v2, score 0, dist 44.0 m,
area 91 m², sources Esri Community Maps. score 0 dist 44.0m area 91m2 margin 0; WEAK/assumptive match (nearest by far, next candidate 288.6m) flagged held-identity.
Anchor = footprint ring vertex-mean (-105.859707825, 40.328397925), never the NRHP point [-105.85921966499996, 40.32865913100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.6×9.5 m block on footprint axes
   (u at 179.2°, front at +v), gambrel roof per nomination/photo.
2. Openings/features: 2 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch; .

Heights eave 3.6 m / total 6.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette log walls [0.44, 0.33, 0.24, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 09000490 Little Buckaroo Ranch Barn

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/2/3/2.5 = 2.50 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: square monitor-roof log-slab barn rendered with gambrel/hip roof and columned porch; weak 44m identity
footprintProblem: unsure-match
