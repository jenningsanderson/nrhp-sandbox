---
nrhp_ref: '14000829'
name: Schwartz, Alexander & Anna, Farm
state: kansas
county: lane
city: Dighton
address: 57 E. Rd. 70
gers_id: aebd5b6d-22d0-432b-b793-6b0d8cbb045b
overture_version: 4
status: finished
held_reason: null
lon: -100.3590751
lat: 38.3657898
eave_height_m: 3.4
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000829
sculpt: sculpt.py
anchor:
  lon: -100.3590751
  lat: 38.3657898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c07ba246fc1659c0461850b9d32e4340ea11595afc1659c012c946d6d02e4340aa2b9fe5f91659c0951d2cadd02e43408095e8d1f91659c0c96c3590d32e4340c07ba246fc1659c0461850b9d32e4340
  bbox:
  - -100.3591524
  - 38.3657433
  - -100.3589978
  - 38.3658363
publishable: true
footprint_problem: complex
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
  sculptor_agent: d25f214a-7771-4765-8e16-73aa24455f7c
  judge_agent: 8aeb3918-cebe-450b-83a8-64b4b02f9ec3
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: fc733223-fb15-443a-82ec-89ee56b0bb63
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000829 — Schwartz, Alexander & Anna, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; photographs embedded in Text PDF viewed (east/south elevations); separate Photos PDF not digitized. c.1928 Craftsman/Bungalow residence, rectangular one-story, hipped corrugated-metal roof exposed rafter tails, ochre stucco over hollow clay tile, gray foundation band, faces south, three-bay front, centered gable entry porch with paired tapered columns on stucco plinths, tri-partite center, 3/1 double-hung windows, east enclosed porch, west two windows, north three bays.

## Match decision

Chosen score 90.0 point-in-footprint, dist 0.0 m, area 128.3 m2, bbox 13.5x10.3 m; margin 84.8 over 62.4 m2 neighbour at 34.8 m rejected as separate smokehouse-scale resource. Identity confidence high for residence; complex flagged.
Anchor = footprint ring vertex-mean (-100.35907510, 38.36578980), never the NRHP point
(-100.35908499999994, 38.36577700000004).

## Model / stages / palette / heights

1. Massing: 13.1x9.9 m one-story block, hipped metal roof. 2. Openings: documented 3/1 rhythm all facades, tri-partite south center, east door. 3. Refinement: south porch columns/plinths, east enclosed porch, foundation band, rafter-tail brackets, steps. Palette ochre stucco / silver metal / dark brown accent. Heights eave 3.4 / total 6.0 m. Smokehouse, barn, windmill not modelled. Mapillary not used.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): south entry porch enlarged (4.7 m wide, 2.15 m projection, gable ridge 4.7 m rising above 3.4 m main eave, tall 1.4 m stucco plinths, paired columns); east enclosed porch enlarged to full bay with two east windows; hip ridge lowered to 5.5 m total; foundation band gray trim, rafter tails all elevations. Regression vs stage-3: window rhythm unchanged.

## Judge reviews

# Judge review — 14000829

Scores: 3/4/2/3/4 = 3.20
Verdict: HELD
Largest discrepancy: south entry porch is undersized and low (roof 2.85-3.75 m, shallow projection) versus the photo's large gabled porch rising above the main eave on tall plinths, and the east enclosed porch is reduced to a small bay
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Independent judge, stage-3 candidate.gltf render compared with nomination Section 7 and cached photos; sculpt.py not edited.

Evidence: Section 7 + embedded photos schwartz-t-19/20/21 vs render-14000829. One-story rectangular block, hipped corrugated-metal roof, ochre stucco, regular 3/1 rhythm, tri-partite south center and paired porch columns/plinths are present; roof reads steep/dominant, rafter tails only front/back, foundation band is dark brown accent not gray stucco with tile strip. Residence-only model in a farm complex (smokehouse/barn/windmill separate) is correctly flagged; footprint point-in-polygon score 90, 13.5x10.3 m. Regression/detail: windows regular, no chimney/dormer/signage in evidence; porch pediment/columns are the silhouette shortfall.

## Re-judge — stage-5 (independent)
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: hipped metal roof still reads steep/dominant and foundation band is dark accent rather than gray stucco, though enlarged south porch now rises above eave on tall plinths and east enclosed porch is full-bay
footprintProblem: complex

Order massing/openings/features/materials/footprint. Stage-5 render vs Section 7 + embedded photos: one-story ochre stucco residence, lowered 5.5 m hip ridge, regular 3/1 rhythm/tri-partite centre, paired porch columns, rafter tails all elevations. Residence-only in farm complex correctly flagged (smokehouse/barn/windmill separate); footprint point-in-polygon score 90. Regression vs stage-3: window rhythm unchanged, no chimney/dormer/signage invented.
