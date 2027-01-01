---
nrhp_ref: 92000809
name: North La Junta School
state: colorado
county: otero
city: La Junta
address: Jct. of CO 109 and CO 194
gers_id: 81d8d2be-f01e-4d65-b3f6-70c91050da24
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.5308823
lat: 38.000629575
eave_height_m: 6.8
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000809
sculpt: sculpt.py
anchor:
  lon: -103.5308823
  lat: 38.000629575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008badfb22fce159c0ee8623fe17004340fc091d2afce159c00f5c8a5011004340b19586d0f7e159c05622f54311004340403965c9f7e159c0ca0c65f2170043408badfb22fce159c0ee8623fe17004340
  bbox:
  - -103.5310159
  - 38.0005269
  - -103.5307487
  - 38.0007322
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000809 — North La Junta School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; raised basement, entry porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

It is a two-story, rectangular (64' x 68'), brick structure designed by Walter Dubree and built by J. The building has a full high basement, a low pitched hip roof with relatively wide overhanging eaves with exposed rafters. There is an inscription stone on the front face of the building which reads "North La Junta" above a covered porch which leads to the main entrance between the basement level and first floor. At ground level on either side of the porch, there are stairs leading down to two basement entrances, one for girls and one for boys. As was common for schoolhouses of the period, much of the building was segregated by sex, including interior stairways and the exterior basement entrances on either side of the front porch. The exterior walls of the building are of masonry loadbearing construction, clad in red brick in a stretcher bond pattern with white brick trim.

## Match decision

Chosen GERS `81d8d2be-f01e-4d65-b3f6-70c91050da24` v4, score 90.0, dist 0.0 m,
area 528 m², sources Microsoft ML Buildings. score 90.0 dist 0.0m area 528m2 margin 90.0.
Anchor = footprint ring vertex-mean (-103.5308823, 38.000629575), never the NRHP point [-103.53081294299994, 38.00065417400003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.3×22.5 m block on footprint axes
   (u at 179.6°, front at +v), hip roof per nomination/photo.
2. Openings/features: 7 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; raised basement, entry porch.

Heights eave 6.8 m / total 13.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.52, 0.28, 0.2, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 92000809 North La Junta School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2.5/3/4.5 = 3.20 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: low-pitch hip rendered steep; raised basement and covered entry porch only token, oversize chimney
footprintProblem: none
