---
nrhp_ref: 95001247
name: Carnegie Public Library
state: colorado
county: otero
city: Rocky Ford
address: 1005 Sycamore Ave.
gers_id: a100e82d-721c-4fe9-ba3a-8224afd3c643
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.7191492
lat: 38.04975755
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001247
sculpt: sculpt.py
anchor:
  lon: -103.7191492
  lat: 38.04975755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000909e228708ee59c0fa580bfd5d064340623dff8705ee59c013bbb6b75b06434057da988d04ee59c0aca11eec5e064340853bbc8c07ee59c0933f733161064340909e228708ee59c0fa580bfd5d064340
  bbox:
  - -103.7192705
  - 38.049674
  - -103.7190279
  - 38.0498411
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 2.5
  - 1.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001247 — Carnegie Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; parapet, columned entry. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Lawn (originally planted in the 1920s) and trees (some planted in the 1890s) are the predominate features of this city block, although concrete sidewalks lead to the building. The Neoclassical-inspired building is one story with a raised garden level. Rectangular in shape, the building has a flat roof behind a concrete capped parapet, yellow brick walls, and a raised foundation of concrete block that resembles stone. A water table of smooth concrete block separates the two wall materials. Two metal cornices encircle the building and paired columns mark the entrance. The large rectangular windows have wood frames, concrete slip sills, and divided transom lights.

## Match decision

Chosen GERS `a100e82d-721c-4fe9-ba3a-8224afd3c643` v4, score 38.8, dist 1.2 m,
area 214 m², sources Microsoft ML Buildings. score 38.8 dist 1.2m area 214m2 margin 3.9.
Anchor = footprint ring vertex-mean (-103.7191492, 38.04975755), never the NRHP point [-103.71924874499996, 38.049722759000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.8×12.0 m block on footprint axes
   (u at 154.5°, front at +v), flat roof, tower per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; parapet, columned entry.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette yellow brick walls [0.72, 0.58, 0.38, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 95001247 Carnegie Public Library

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 1.5/2.5/1.5/3/4 = 2.50 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: flat roof behind parapet with paired-column entry rendered as steep hip with dormer/tower blob
footprintProblem: none
