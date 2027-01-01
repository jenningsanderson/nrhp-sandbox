---
nrhp_ref: 96000241
name: Atwater, Samuel H., House
state: colorado
county: fremont
city: Canon City
address: 821 Macon Ave.
gers_id: 6290c726-d9ad-4ea1-857f-bee517342f75
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.2374152
lat: 38.443467549999994
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000241
sculpt: sculpt.py
anchor:
  lon: -105.2374152
  lat: 38.443467549999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a03ab1e22f4f5ac06d03d259c13843408737c6a9314f5ac06a8fcd44c7384340c28e5abc334f5ac0e8120ebdc5384340db9145f5314f5ac0eb8612d2bf384340a03ab1e22f4f5ac06d03d259c1384340
  bbox:
  - -105.2375327
  - 38.4433539
  - -105.2372977
  - 38.4435812
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000241 — Atwater, Samuel H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; house porch tower. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The sandstone is continued as foundations for the columns on the south and west porches and red sandstone slabs form the column bases. The walls of the structure are constructed of solid fired brick three layers thick. The brick is laid in running bond with flush mortar. Though the exterior brick walls have been painted, the rose sandstone lintels, sills and belt courses have been left natural. The west elevation bay extension contains a balcony on the second story but has since (1944) been enclosed with windows. The east gable end is ornamented with shingles in a variegated pattern and is separated from the brick by a decorative wood frieze of dentils.

## Match decision

Chosen GERS `6290c726-d9ad-4ea1-857f-bee517342f75` v2, score 36.7, dist 3.3 m,
area 270 m², sources OpenStreetMap, Microsoft ML Buildings. score 36.7 dist 3.3m area 270m2 margin 20.5.
Anchor = footprint ring vertex-mean (-105.2374152, 38.443467549999994), never the NRHP point [-105.23728641599996, 38.44337211000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.1×12.2 m block on footprint axes
   (u at 115.4°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 6 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; house porch tower.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood/brick walls [0.7, 0.6, 0.48, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 96000241 Atwater, Samuel H., House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/2.5/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: south/west porches, bay balcony and painted brick barely read; token tower
footprintProblem: none
