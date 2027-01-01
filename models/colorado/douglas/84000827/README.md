---
nrhp_ref: 84000827
name: Castle Rock Elementry School
state: colorado
county: douglas
city: Castle Rock
address: 3rd and Cantril Sts.
gers_id: c0787a1b-3671-454a-8a64-2e2a0df9b15c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.85566086875
lat: 39.37307443125
eave_height_m: 6.8
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000827
sculpt: sculpt.py
anchor:
  lon: -104.85566086875
  lat: 39.37307443125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000001a33897ac1365ac098d3afbecbaf43403e51233ec1365ac0f4c0c760c5af434089c21d5ec6365ac0b97a04edc4af4340d0717f3fc6365ac0f614efb6c1af434059b1aec0c6365ac0d29a30abc1af43405367a494c6365ac0ff2b8606bdaf434053252598c5365ac0b1602c1dbdaf4340d6901381c5365ac023980fadbaaf4340ae484c50c3365ac071bf8ddebaaf4340e904d957c3365ac0a05797aebbaf4340ae34df77c2365ac0ff8de2c1bbaf4340a25813b0c2365ac0e4d70fb1c1af43408c4d2b85c0365ac09d3fb7e1c1af4340bbbabe6ac0365ac02d62331bbfaf4340c297d3afbe365ac0808ea042bfaf4340b0fb3328bf365ac038f988f3cbaf43401a33897ac1365ac098d3afbecbaf4340
  bbox:
  - -104.8558809
  - 39.3728844
  - -104.8553886
  - 39.3734116
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000827 — Castle Rock Elementry School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; school tower, arched entry. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

This structure, built in 1897, is two story, Italian Villa in its style. It consists of a L-shaped main block, with a three-story tower inset in the right angle of the L. Elements featured in its Italianate design are a round arched entrance on the front (west) facade, brackets under the wide bellcast roof eaves as well as the tower which extends above the roof line. All stones are squared with rough-cut faces laid in regular, but sometimes broken, continuous courses. The pointing between the stones have tooled beaded joints. The forward wing of the original two-story building has six identical bays.

## Match decision

Chosen GERS `c0787a1b-3671-454a-8a64-2e2a0df9b15c` v2, score 90.0, dist 0.0 m,
area 1257 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 1257m2 margin 53.8.
Anchor = footprint ring vertex-mean (-104.85566086875, 39.37307443125), never the NRHP point [-104.85576627499995, 39.372887569000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.1×30.6 m block on footprint axes
   (u at 93.3°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; school tower, arched entry.

Heights eave 6.8 m / total 16.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.6, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 84000827 Castle Rock Elementry School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/3/2/3.5/2 = 2.50 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: L-shaped block with inset flat-cap tower collapsed into merged-complex pyramid mass with spire token
footprintProblem: too-big
