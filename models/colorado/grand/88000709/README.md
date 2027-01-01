---
nrhp_ref: 88000709
name: Cozens Ranch House
state: colorado
county: grand
city: Fraser
address: CO 40 1 1/2 mi. S of Fraser
gers_id: bfc79cd0-6488-4e11-9e05-105a9821e73b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.79040185
lat: 39.93229425
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000709
sculpt: sculpt.py
anchor:
  lon: -105.79040185
  lat: 39.93229425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006c2409c295725ac0de6badd458f74340d62d4cf097725ac0e51ab0f556f74340e9143f2196725ac0d693540152f743407f0bfcf293725ac0cfe451e053f743406c2409c295725ac0de6badd458f74340
  bbox:
  - -105.7905236
  - 39.9321901
  - -105.7902801
  - 39.9323984
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000709 — Cozens Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; ranch house, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The Cozens Ranch House is a 1 and % story vernacular board and batten structure constructed in 1874. The ranch house sits 50-75 feet east of the historic wagon road, now U. The Fraser River flows within 200 feet of the rear of the house. (See photo 9 of 10.) Present structures near the ranch house are a house and several buildings across the Fraser River, including the remains of the purported original 1872 Cozens homestead log cabin. The house and stage stop are constructed of six inch thick planked logs and are faced on the exterior, probably at the time of construction, with vertical boards and battens. The post office and the privy addition are of vertical board construction and the east shed has a stone wall sunk two feet into the ground for a cold storage room.

## Match decision

Chosen GERS `bfc79cd0-6488-4e11-9e05-105a9821e73b` v1, score 26.8, dist 13.2 m,
area 251 m², sources OpenStreetMap. score 26.8 dist 13.2m area 251m2 margin 19.9.
Anchor = footprint ring vertex-mean (-105.79040185, 39.93229425), never the NRHP point [-105.79064701399994, 39.93226789900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.3×13.0 m block on footprint axes
   (u at 119.4°, front at +v), gable roof per nomination/photo.
2. Openings/features: 6 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; ranch house, porch.

Heights eave 6.8 m / total 11.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 88000709 Cozens Ranch House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/3/2/3.5/2.5 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: one-and-half-story board-and-batten house with shed porch modelled two stories, steep roof, oversize footprint
footprintProblem: too-big
