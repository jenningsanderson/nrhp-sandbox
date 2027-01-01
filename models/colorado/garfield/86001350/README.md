---
nrhp_ref: 86001350
name: Starr Manor
state: colorado
county: garfield
city: Glenwood Springs
address: 901 Palmer Ave.
gers_id: 1f1b4487-b5f1-4026-8abb-41fdd5a6de6d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.32087100000001
lat: 39.545118333333335
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001350
sculpt: sculpt.py
anchor:
  lon: -107.32087100000001
  lat: 39.545118333333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000739f1c0588d45ac087a2409fc8c543403048fab48ad45ac087a2409fc8c543403048fab48ad45ac03ca1d79fc4c54340738577b988d45ac03ca1d79fc4c54340738577b988d45ac00ce9f010c6c54340739f1c0588d45ac00ce9f010c6c54340739f1c0588d45ac087a2409fc8c54340
  bbox:
  - -107.320966
  - 39.545063
  - -107.320802
  - 39.545185
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.5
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

# 86001350 — Starr Manor

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; wrap porch, bay window, cross gable. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

It is a large single, detached, two and a half story frame dwelling, covered with vertical and horizontal wood siding on the first floor and fishscale shingles on the second and attic stories. The style is essentially Queen Anne as represented by textured wall surfaces, a wrap-around porch, multi-gabled roof, stained glass transoms, semi-circular projecting bay, and details such as spindles, sunbursts, and pendants. Dominant on the front elevation is the projecting curved entry which .extends above to a second story bay, and .the open porch which wraps around.the front and north side of the house. The porch features ..original Tuscan columns and a recently ^restored balustrade with balusters identical to the turned spindled railing added in 1910. Latticework covering the basement level under the porch, evident in early photos, was also replicated. Second story windows in the projecting bay are also curved, double-hung sash with molded window surrounds.

## Match decision

Chosen GERS `1f1b4487-b5f1-4026-8abb-41fdd5a6de6d` v1, score 90.0, dist 0.0 m,
area 173 m², sources OpenStreetMap. score 90.0 dist 0.0m area 173m2 margin 68.6.
Anchor = footprint ring vertex-mean (-107.32087100000001, 39.545118333333335), never the NRHP point [-107.32086861299996, 39.54515635100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.9×13.4 m block on footprint axes
   (u at 90.0°, front at +v), gable roof per nomination/photo.
2. Openings/features: 4 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; wrap porch, bay window, cross gable.

Heights eave 6.8 m / total 11.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.75, 0.68, 0.55, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 86001350 Starr Manor

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/3.5/4.5 = 3.20 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: wrap-around porch is floating flat plane; curved bay and multi-gabled Queen Anne roof missing
footprintProblem: none
