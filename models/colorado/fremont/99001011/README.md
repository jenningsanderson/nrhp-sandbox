---
nrhp_ref: 99001011
name: Canon City State Armory
state: colorado
county: fremont
city: Canon City
address: 110 Main St.
gers_id: 5f8d8581-403b-4e85-8c56-6ff8fc48e622
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.24547984
lat: 38.43795548
eave_height_m: 7.7
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001011
sculpt: sculpt.py
anchor:
  lon: -105.24547984
  lat: 38.43795548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a327c00bb64f5ac0d8987c58143843406c956071b84f5ac02cb7b41a123843403dcca843b84f5ac009b3bfa2113843409e561badb44f5ac04332891f08384340d4e87a47b24f5ac03c0dbd6a0a384340a327c00bb64f5ac0d8987c5814384340
  bbox:
  - -105.2456325
  - 38.4377479
  - -105.2452563
  - 38.4381209
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.0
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

# 99001011 — Canon City State Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; armory parapet towers. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The rectangular plan, two-story brick building shows influences of the Mediterranean style with roundarched windows and corbelling. Towers with tan stuccoed walls anchor each front corner of the building. The variegated brick ranges in color from blond to dark red. The walls are a running bond; rowlock bricks form archivolts, lugsills and stringcoursing; a soldier course creates the labels above the first story windows. The building has a full basement and a reinforced concrete foundation. The combination flat and bowstring truss roof is covered with rolled asphalt and a brick chimney extends up from the southeastern corner of the building.

## Match decision

Chosen GERS `5f8d8581-403b-4e85-8c56-6ff8fc48e622` v3, score 51.1, dist 6.0 m,
area 584 m², sources OpenStreetMap, Microsoft ML Buildings. score 51.1 dist 6.0m area 584m2 margin 35.6.
Anchor = footprint ring vertex-mean (-105.24547984, 38.43795548), never the NRHP point [-105.24563336799997, 38.43794753100008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.2×14.9 m block on footprint axes
   (u at 120.9°, front at +v), flat roof, tower per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; armory parapet towers.

Heights eave 7.7 m / total 11.9 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.62, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 99001011 Canon City State Armory

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: stucco corner towers and bowstring roof missing under dark flat mass
footprintProblem: none
