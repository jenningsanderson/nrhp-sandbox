---
nrhp_ref: 1048819
name: Santa Fe Railway Manzanola Depot
state: colorado
county: otero
city: Manzanola
address: 212 N. Grand Ave.
gers_id: 804ea775-4afa-4aaa-8f74-3c1e3667f627
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.8668330125
lat: 38.1097792
eave_height_m: 4.1
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000363
sculpt: sculpt.py
anchor:
  lon: -103.8668330125
  lat: 38.1097792
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000032aab1297cf759c0dad836d60f0e4340fa28232e80f759c00e9e094d120e4340836852af80f759c0da626d42100e4340c6aea3607cf759c040344e9e0d0e4340a34bee667cf759c0a0b250210d0e4340f1c05b7b7af759c0b8848dfc0b0e4340af16e98f7af759c0d66f26a60b0e434028f4fa9378f759c08a0629780a0e43409f3e027f78f759c000db66cf0a0e4340e60709ac77f759c0605969520a0e43408da89a6a77f759c053910a630b0e4340f98c9f2177f759c018a76b370b0e434088a647ae76f759c08e75711b0d0e4340cf3b044477f759c09a0986730d0e43401c075e2d77f759c04c9a50d20d0e434008b8d6cd7bf759c098fd158d100e434032aab1297cf759c0dad836d60f0e4340
  bbox:
  - -103.8672293
  - 38.10969
  - -103.8666187
  - 38.1099335
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 2.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000363 — Santa Fe Railway Manzanola Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; mission parapet gable ends, wide eaves. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The one-story red brick building is surrounded by a level, open, dirt and gravel lot. The rectangular plan, 28' x 167' building runs east and west and parallel to the railroad tracks. The one-story, combination passenger and freight depot is built of red brick walls in a running bond pattern, a concrete foundation, and a gabled asphalt roof. Concrete was used in the coping, lintels, keystones, corbels, and the sill course that encircles the passenger portion of the building. The east end of the depot with its gabled roof and decorative detailing served passengers and their baggage. The plain, west end with its flat roof was for freight.

## Match decision

Chosen GERS `804ea775-4afa-4aaa-8f74-3c1e3667f627` v3, score 90.0, dist 0.0 m,
area 539 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 539m2 margin 85.0.
Anchor = footprint ring vertex-mean (-103.8668330125, 38.1097792), never the NRHP point [-103.86690499699995, 38.10979251100008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.9×11.5 m block on footprint axes
   (u at 159.6°, front at +v), gable roof per nomination/photo.
2. Openings/features: 9 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; mission parapet gable ends, wide eaves.

Heights eave 4.1 m / total 8.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.5, 0.24, 0.18, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 04000363 Santa Fe Railway Manzanola Depot

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/2.5/4.5 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: mission-parapet passenger end with sign/canopy and flat-roof freight west end not differentiated; pale walls vs red brick
footprintProblem: none
