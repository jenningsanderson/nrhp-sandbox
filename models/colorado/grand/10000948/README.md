---
nrhp_ref: 10000948
name: Greenwood Lodge
state: colorado
county: grand
city: Grand Lake
address: 161 CR 451
gers_id: 9a939d40-00e6-4831-a632-8538c74c5271
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.88948675
lat: 40.21597575
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000948
sculpt: sculpt.py
anchor:
  lon: -105.88948675
  lat: 40.21597575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004cc79c67ec785ac02dcc423ba71b4440aa81e673ee785ac04be5ed08a71b444080d4264eee785ac05fecbdf8a21b44403a5cab3dec785ac07157af22a31b44404cc79c67ec785ac02dcc423ba71b4440
  bbox:
  - -105.889554
  - 40.215911
  - -105.889419
  - 40.216041
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000948 — Greenwood Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); lodge. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

Summary Paragraph Greenwood Lodge, a log cabin, was built in 1932 under a special use permit on the Arapaho and Roosevelt National Forest. (Most of the trees around the Lodge were removed in 2006 under the Forest Service special use permit requirements because of lodgepole beetle kill.) The one-story cabin (which does not dominate the cultural landscape) sits on a small hill about two miles west of Shadow Mountain Lake. The Rustic style cabin is 32’ square with an attached porch on the fagade. Whole peeled logs with V-notching create the exterior walls, rubble masonry perimeter walls comprise the foundation, and native stone forms the centrally placed chimney. A front-gabled roof tops the building and green composition shingles originally sheathed the roof. A brown metal roof that matches the stain used on the logs and trim, replaced the composition shingles in 1983 to address wildfire safety concerns.

## Match decision

Chosen GERS `9a939d40-00e6-4831-a632-8538c74c5271` v4, score 90.0, dist 0.0 m,
area 148 m², sources Microsoft ML Buildings. score 90.0 dist 0.0m area 148m2 margin 90.0.
Anchor = footprint ring vertex-mean (-105.88948675, 40.21597575), never the NRHP point [-105.88950351799997, 40.21600354100008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×10.7 m block on footprint axes
   (u at 93.5°, front at +v), gable roof per nomination/photo.
2. Openings/features: 4 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; lodge.

Heights eave 6.8 m / total 10.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette log/wood walls [0.5, 0.38, 0.28, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 10000948 Greenwood Lodge

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2.5/3/2.5 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: one-story 32ft-square log cabin modelled two stories on oversize footprint
footprintProblem: too-big
