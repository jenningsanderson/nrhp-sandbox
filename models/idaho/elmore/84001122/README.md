---
nrhp_ref: '84001122'
name: Glenns Ferry School
state: idaho
county: elmore
city: Glenns Ferry
address: Cleveland St.
gers_id: e4d0c702-7e9b-4ca6-9b3f-0c3761de7a6d
overture_version: 2
status: finished
held_reason: null
lon: -115.300485
lat: 42.9503323
eave_height_m: 9.0
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001122
sculpt: sculpt.py
anchor:
  lon: -115.300485
  lat: 42.9503323
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b44735339d35cc004a9b981a7794540c8f8e6ed3ed35cc05e42aacda4794540a53ca9e53dd35cc090aadcfa9f7945401f6ee23f38d35cc0659588a6a27945409b44735339d35cc004a9b981a7794540
  bbox:
  - -115.3007159
  - 42.9501947
  - -115.3003082
  - 42.9504244
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 84001122 — Glenns Ferry School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1909 Glenns Ferry School: rectangular native-stone 2.5 stories on raised basement, ten bays front (northwest), eleven rear, six each side, rusticated random-course stone, outset centered front tower above hipped main roof with two-tiered pyramidal tower roof, 1/1 sash in white frames, continuous lighter stone lintel/sill bands, Romanesque-arch double-door entry in light stone through tower, rear centered double doors, modillions, finials, tower corner piers; contributory one-story brick lavatory behind with pyramidal roof. Photo viewed from northwest.

## Match decision

Top candidate score 131.3 point-in, named Glenns Ferry Historical Museum (school now museum), 504 m2 29.5x17.2 m; decisive. Second candidate 3af1e691 80 m2 south is consistent with lavatory but not separately footprinted in model; lavatory modelled generically behind main block and flagged.
Anchor = footprint ring vertex-mean (-115.3004850, 42.9503323), never the NRHP point
(-115.30042425099998, 42.95034632000005). Chosen candidate score 131.3, dist 0.0 m,
area 504.3 m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.65 'Glenns Ferry Historical Museum'", 'road-name in building name'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.4x17.2 m block on footprint axes (u at -162°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 9.0 m / total 15.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.48, 0.4, 0.34, 1], roof [0.34, 0.32, 0.3, 1], accent [0.84, 0.8, 0.72, 1], texture stone.
Gaps: Lavatory exact footprint not claimed; tower tiers simplified. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 84001122

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Tower two-tier pyramidal roof is simplified and finials/modillions are weak; contributory lavatory behind is generic and its exact footprint is not claimed.
footprintProblem: none

2.5-story rusticated stone block on raised basement, hipped roof, outset centred tower, 10 front / 11 rear / 6 side bays, lintel-sill bands and Romanesque-arch entry match text and northwest photo; named point-in footprint.
