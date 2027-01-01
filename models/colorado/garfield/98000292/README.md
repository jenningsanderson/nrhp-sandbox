---
nrhp_ref: 98000292
name: Earnest Ranch
state: colorado
county: garfield
city: Glenwood Springs
address: 6471  Co. Rd. 117
gers_id: b495c4fa-6974-4d6c-8c4c-0970bbff828e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.3121895
lat: 39.44044466666667
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000292
sculpt: sculpt.py
anchor:
  lon: -107.3121895
  lat: 39.44044466666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009128b4acfbd35ac05ebc1fb75fb843400859164cfcd35ac07cd5ca845fb84340f6ed2422fcd35ac0ffe7305f5eb843401689096af8d35ac04c512e8d5fb8434033880fecf8d35ac086e7a56263b84340857afa08fcd35ac01b65fd6662b843409128b4acfbd35ac05ebc1fb75fb84340
  bbox:
  - -107.312274
  - 39.44038
  - -107.312037
  - 39.440533
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000292 — Earnest Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; ranch house. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

In addition to the buildings, the ranch is also occupied by a crop field surrounding the barn, a non-historic spring-fed trout pond south of the house, a grassed yard and mature trees to the east, south and southwest of the house, Four Mile Creek (which bisects the property), a modern log footbridge crossing the creek, and a wooded hillside to the west of the buildings. General and Elevation Descriptions - Ranch House________ The symmetrical 1-1/2 story ranch house, constructed in 1926, has a rectangular plan (32' x 4V) and faces east toward the adjacent county road. The structure is essentially a log bungalow, resting on a foundation of poured concrete. The house's exterior walls consist of unpainted logs, square hewn on the interior sides with the outside left rounded and covered with bark, although the bark has fallen off most of these exposed surfaces over the years. The ends of the logs are square notched, and chinking consists of wood strips overlain with concrete. The house has a steep hipped roof with asphalt shingles and exposed rafter ends.

## Match decision

Chosen GERS `b495c4fa-6974-4d6c-8c4c-0970bbff828e` v2, score 37.5, dist 2.5 m,
area 234 m², sources OpenStreetMap, Microsoft ML Buildings. score 37.5 dist 2.5m area 234m2 margin 1.3.
Anchor = footprint ring vertex-mean (-107.3121895, 39.44044466666667), never the NRHP point [-107.31227635999994, 39.44045917500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.8×12.5 m block on footprint axes
   (u at 11.5°, front at +v), gable roof per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney, dormers; ranch house.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette log/wood walls [0.45, 0.35, 0.26, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 98000292 Earnest Ranch

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/2/2.5 = 2.40 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: steep hipped log bungalow with dormers rendered as pale gable block; footprint double documented 32x41ft plan
footprintProblem: too-big
