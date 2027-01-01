---
nrhp_ref: 78000856
name: Spring Valley School
state: colorado
county: douglas
city: Larkspur
address: E of Larkspur at Spring Valley and Lorraine Rds.
gers_id: 0154c2e8-cf38-405a-87a6-d192d8504431
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.7700564
lat: 39.15207425
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000856.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000856.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000856
sculpt: sculpt.py
anchor:
  lon: -104.7700564
  lat: 39.15207425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008183ac5d49315ac0f79ad486799343408183ac5d49315ac0ab09fda776934340dbfcbfea48315ac0ab09fda776934340dbfcbfea48315ac053f245d6759343402efeb62748315ac053f245d6759343402efeb62748315ac0ab09fda776934340c9946afa47315ac0ab09fda776934340c9946afa47315ac0f79ad486799343408183ac5d49315ac0f79ad48679934340
  bbox:
  - -104.7701029
  - 39.1520336
  - -104.7700182
  - 39.1521462
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.0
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

# 78000856 — Spring Valley School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; schoolhouse bell cupola. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The schoolhouse itself is a single, detached one-story building made of native lumber purchased from a nearby sawmill. The structure is basically rectangular in shape with a small projection on the south facade. The east or main facade has four bays including a door located in the projection. The west facade has three bays, the south facade one bay, and the north facade no bays. Both the main structure and the projection have gabled roofs. The structure has a stone foundation (now overlaid with cement) and a clapboard exterior built over a balloon frame.

## Match decision

Chosen GERS `0154c2e8-cf38-405a-87a6-d192d8504431` v1, score 38.2, dist 1.8 m,
area 82 m², sources Esri Community Maps. score 38.2 dist 1.8m area 82m2 margin 2.9.
Anchor = footprint ring vertex-mean (-104.7700564, 39.15207425), never the NRHP point [-104.77011466199997, 39.15215929100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.8×7.0 m block on footprint axes
   (u at 90.0°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; schoolhouse bell cupola.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.85, 0.8, 0.7, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 78000856 Spring Valley School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2.5/2/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: entry projection and documented bay counts barely read; dark clapboard reads pale
footprintProblem: none
