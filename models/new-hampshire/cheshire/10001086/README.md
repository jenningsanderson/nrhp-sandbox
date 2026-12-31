---
nrhp_ref: 10001086
name: Shedd--Porter Memorial Library
state: new-hampshire
county: cheshire
city: Alstead
address: 3 Main St
gers_id: 0c3df498-8406-4c76-880f-07951076e9dc
overture_version: 4
status: finished
lon: -72.36168368333334
lat: 43.149129200000004
eave_height_m: 6.6
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001086
sculpt: sculpt.py
anchor:
  lon: -72.36168368333334
  lat: 43.149129200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000059b841c251752c0bd2a61b719934540b63984e0271752c0bdfc4e9319934540fee8e5c1271752c013831b8414934540a0be0a95241752c0902e36ad149345407c5b559b241752c096a3b6c315934540f3469c04251752c01926aebe15934540059b841c251752c0bd2a61b719934540
  bbox:
  - -72.3618089
  - 43.1490636
  - -72.3616078
  - 43.1492223
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001086 — Shedd--Porter Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text Section 7 read (Photos PDF not digitized; photo referenced in text): Shedd-Porter Memorial Library, white granite ashlar over brick, about 57ft wide x 53ft deep, single tall story above elevated basement, projecting front/rear pavilions, granite plinth, full entablature + granite parapet with copper anthemia screen, quoins, east facade central entrance in pavilion projecting 6-7ft, pedimented Ionic aedicule with two monolithic granite Ionic columns, mahogany double doors glazed transom, wide flanking windows, 18ft-wide flight of nine granite steps from Main St.

## Match decision

Top candidate 0c3df498 score38.2 dist1.8m area240m2 bbox16.5x17.6m matching 57x53ft; neighbours 34m+ rejected. Identity: confident (score>=34). Chosen GERS `0c3df498-8406-4c76-880f-07951076e9dc` v4,
score 38.2, dist 1.8 m, area 239.6 m², sources
Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.3616837, 43.1491292), never the NRHP point
(-72.36158996099994, 43.14911020000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at 0° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 6.6 m / total 7.9 m. Eave 6.6m/total 7.9m parapet from tall single story + basement form in Section 7; no Overture height used.

## Judge reviews

# Judge review — 10001086 Shedd--Porter Memorial Library
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Copper roof/parapet anthemia screen is missing — flat beige slab with three front blocks instead of granite parapet with copper anthemia around the roof.
footprintProblem: none
Massing matches Section 7 closely: ~57x53ft granite block, projecting front/rear pavilions, elevated basement/plinth and nine granite steps; footprint bbox matches the stated dimensions.
Central east entrance with two Ionic columns, wide flanking windows and regular side windows are present.
Quoins, full entablature detail and the pedimented aedicule triangle are thin/absent in render; mahogany doors read as plain brown.
Materials: pale granite ashlar is right, copper roof color is not.
