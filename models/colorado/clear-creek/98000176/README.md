---
nrhp_ref: 98000176
name: Methodist Episcopal Church
state: colorado
county: clear-creek
city: Idaho Springs
address: 1414 Colorado Blvd.
gers_id: 49b0bfb8-5846-4e44-b237-92430d053352
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.516985875
lat: 39.743102058333335
eave_height_m: 3.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000176
sculpt: sculpt.py
anchor:
  lon: -105.516985875
  lat: 39.743102058333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005424bac216615ac0f616c5611fdf434029e78bbd17615ac0ba2c26361fdf43401e6a807717615ac057bbdc161bdf434083ed71f016615ac03a741f251bdf4340dcf0bbe916615ac03a8ec4701adf43404923b08314615ac0a55824dc1adf4340967840d914615ac0d8fd19941fdf43407212efa515615ac0f644d7851fdf4340b3ea73b515615ac049298d3d20df4340016e162f16615ac08abcf61620df43400d78f41a16615ac0de78d21d1fdf43404e08c2ba16615ac00ecf5cf11edf43405424bac216615ac0f616c5611fdf4340
  bbox:
  - -105.517074
  - 39.7429944
  - -105.5168771
  - 39.7431714
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 2.0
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

# 98000176 — Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; church tower, gothic windows. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The building's irregular plan consists of three major components: the main rectangular portion which includes the nave and a Sunday School room, a choir alcove on the west, and the main entry porch and bell tower and narthex on the east. At that time, space for the Sunday School was created by extending the building approximately 16' to the south, the choir alcove was added toward the north end of the west wall, and a redesigned brick entry porch and tower were completed on the east. The foundation of the building is of rubble stone masonry. A partial basement, with two small arched window openings on the south, is under the Sunday School extension. A stone reading "Methodist Church Incorporated 1868, 1962 Box Inside, CO River Stone by Perry R Barnes" faces east. Upon examination, a slight variation in the texture and installation of the bricks used in 1880 and in 1905 remains evident.

## Match decision

Chosen GERS `49b0bfb8-5846-4e44-b237-92430d053352` v3, score 33.2, dist 6.8 m,
area 245 m², sources OpenStreetMap, Microsoft ML Buildings. score 33.2 dist 6.8m area 245m2 margin 2.0.
Anchor = footprint ring vertex-mean (-105.516985875, 39.743102058333335), never the NRHP point [-105.51711807799995, 39.74297539100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.4×14.1 m block on footprint axes
   (u at 96.3°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, gothic openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; church tower, gothic windows.

Heights eave 3.6 m / total 8.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood/stone walls [0.85, 0.8, 0.7, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 98000176 Methodist Episcopal Church

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/2/4 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: brick entry tower with spire and large Gothic window reduced to token tower and floating cross
footprintProblem: none
