---
nrhp_ref: 98001244
name: Glenwood Springs Hydroelectric Plant
state: colorado
county: garfield
city: Glenwood Springs
address: 601 6th St.
gers_id: fd6f1d02-ef5c-4713-8dec-f7ed47af4fbc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.3211375
lat: 39.55031925
eave_height_m: 3.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001244
sculpt: sculpt.py
anchor:
  lon: -107.3211375
  lat: 39.55031925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002e9276a38fd45ac0681f2bf86dc64340a1bb24ce8ad45ac07a56d28a6fc64340487023658bd45ac077baf3c473c64340d446753a90d45ac09607e92972c643402e9276a38fd45ac0681f2bf86dc64340
  bbox:
  - -107.321303
  - 39.550231
  - -107.320972
  - 39.550408
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001244 — Glenwood Springs Hydroelectric Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; hydro plant gable hall. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The main 42' x 60' Hydroelectric Plant structure is rectangular in shape, with a 19' x 32' addition to the east and another 10' x 1 6' addition to the west, both of them constructed during the mid-1890s. While the main building is a tall two-story vernacular structure giving the appearance of a house, the additions are all single story in height. Constructed above a raised concrete foundation, the brick walls of the Hydroelectric Plant are finished on the exterior with smooth white stucco that makes the building appear to be constructed of concrete (this material was probably added in the late 1940s). Laid in running bond coursing, the exterior walls are ornamented with simple recessed panels and heavy stone sills and lintels. All windows on the original structure, except for those in the dormers, are set in wood frames with stone lintels and slip sills. The roof of the main building is composed of intersecting gables, exposed rafters with fascia boards, tin ridge caps, wood shingles, and closed gables with pent roofs on the east and west.

## Match decision

Chosen GERS `fd6f1d02-ef5c-4713-8dec-f7ed47af4fbc` v2, score 90.0, dist 0.0 m,
area 378 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 378m2 margin 74.7.
Anchor = footprint ring vertex-mean (-107.3211375, 39.55031925), never the NRHP point [-107.32115894799995, 39.55037592600007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.9×14.6 m block on footprint axes
   (u at 12.1°, front at +v), gable roof per nomination/photo.
2. Openings/features: 8 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney, dormers; hydro plant gable hall.

Heights eave 3.6 m / total 8.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stucco walls [0.85, 0.82, 0.75, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 98001244 Glenwood Springs Hydroelectric Plant

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3.5/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: intersecting-gable two-story main block and one-story additions collapsed into single low gable hall
footprintProblem: none
