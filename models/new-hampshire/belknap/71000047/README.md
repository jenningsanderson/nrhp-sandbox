---
nrhp_ref: 71000047
name: Busiel--Seeburg Mill
state: new-hampshire
county: belknap
city: Laconia
address: Mill St.
gers_id: f84992c0-d15d-4aae-b2a7-58eb982872f3
overture_version: 2
status: finished
held_reason: null
lon: -71.468174767
lat: 43.527947167
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000047
sculpt: sculpt.py
anchor:
  lon: -71.468174767
  lat: 43.527947167
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000b9da2f44f3dd51c0fd49213592c34540787874c8f2dd51c0788da72f95c345407a1dcc81f9dd51c07168db7a97c34540bc7f87fdf9dd51c0f624558094c3454082148612f7dd51c038a4518193c3454005c58f31f7dd51c03ec3e5c292c34540c379ddc7f6dd51c03e95d39e92c3454064d0645af6dd51c014e8137992c34540e11f5b3bf6dd51c0a388563893c34540b9da2f44f3dd51c0fd49213592c34540
  bbox:
  - -71.4683832
  - 43.5278994
  - -71.4679433
  - 43.5280603
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000047 — Busiel--Seeburg Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Text + Photos viewed: Busiel-Seeburg granite hosiery mill begun 1853, eastern half + 1878 western half, 3 stories + attic over basement, brick, granite sills/lintels, dentiled cornice/gable banding, arched attic window west end, square attic windows east end, south stair tower offset into earlier half with double door, 3 front windows, arched top-story windows with dentil/keystone, heavy cornice, octagonal cupola pointed roof. Photo gable end from SW + tower confirms dormer/monitor row.

## Match decision

Reassigned confident: REJECTED top 4807b6f0 'Belknap Mill' (that is 71000046, point-in-footprint there); chose f84992c0 score50.0 exact OSM name 'Busiel-Seeburg Mill' area361.2m2 dist62.7m to locator point across Mill St/river bend. Parking footprint b7c8b6d7 rejected.
Chosen GERS `f84992c0-d15d-4aae-b2a7-58eb982872f3` v2, score 50.0, dist 62.7 m,
area 361.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.468174767, 43.527947167), never the NRHP point
(-71.46867482199997, 43.52744359900004).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at -13°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.

Heights eave 11.0 m / total 14.6 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 71000047 Busiel--Seeburg Mill
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Add tall stack chimney seen in photo and open/detail octagonal cupola arches.
footprintProblem: none
Long 3-story-plus-attic brick mill with offset south stair tower matches reassigned named footprint across from Belknap Mill.
Regular sash bays, tower double door, arched top window and roof dormers follow photo; east/west attic window distinction is only partly shown.
Octagonal pointed cupola on tower is correct silhouette but solid; dentil/keystone and granite trim are minimal.
Exact OSM name reassignment is convincing despite locator offset; footprint 4.
