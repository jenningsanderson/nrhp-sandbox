---
nrhp_ref: 07001394
name: Rocky Ford Post Office
state: colorado
county: otero
city: Rocky Ford
address: 401 9th St.
gers_id: 9dd27a5c-78c0-43cc-86af-c180bf807cbb
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.72021485
lat: 38.05521983333333
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001394.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001394.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001394
sculpt: sculpt.py
anchor:
  lon: -103.72021485
  lat: 38.05521983333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000883144a918ee59c0a31529de12074340ffbdca9019ee59c07f81c58613074340e1b88c9b1aee59c0454772f90f074340b374aa2116ee59c05f679eb70c074340a8870dbb14ee59c0df05007d11074340299fd44d18ee59c0ea79371614074340883144a918ee59c0a31529de12074340
  bbox:
  - -103.720374
  - 38.0550756
  - -103.7200153
  - 38.0553005
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001394 — Rocky Ford Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); classical revival parapet. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

A grocery store is located northeast of the post office on the same block. A stone memorial to George Swink sits in the adjacent grocery store parking lot. (Swink was one of the first settlers in Rocky Ford and his house was demolished to make way for the post office.) The Rocky Ford Post Office is a one-story plus basement Classical Revival building. The rectangular plan, flat-roofed building measures 70' x 60'. It rests on a hollow tile and brick foundation. It is clad in multi-hued brown brick laid in a stretcher bond with brick quoins.

## Match decision

Chosen GERS `9dd27a5c-78c0-43cc-86af-c180bf807cbb` v5, score 32.3, dist 7.7 m,
area 446 m², sources OpenStreetMap, Microsoft ML Buildings. score 32.3 dist 7.7m area 446m2 margin 16.8.
Anchor = footprint ring vertex-mean (-103.72021485, 38.05521983333333), never the NRHP point [-103.72039719199995, 38.05510661200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.8×17.3 m block on footprint axes
   (u at 155.4°, front at +v), flat roof per nomination/photo.
2. Openings/features: 8 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; classical revival parapet.

Heights eave 3.6 m / total 4.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.45, 0.3, 0.2, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 07001394 Rocky Ford Post Office

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/3/2/2.5/4 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: flat roof behind Classical Revival parapet rendered as steep pyramid hip with spurious chimney
footprintProblem: none
