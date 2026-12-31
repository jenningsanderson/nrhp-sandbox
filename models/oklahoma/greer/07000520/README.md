---
nrhp_ref: '07000520'
name: Hotel Franklin
state: oklahoma
county: greer
city: Mangum
address: 217 West Jefferson
gers_id: 603efc0b-9439-4e26-b39b-d2cf88551069
overture_version: 2
status: finished
held_reason: null
lon: -99.50701435
lat: 34.87392405
eave_height_m: 17.0
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000520
sculpt: sculpt.py
anchor:
  lon: -99.50701435
  lat: 34.87392405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b423303171e058c06f9406c8e16f41400056478e74e058c021c9acdee16f414071c971a774e058c0a95b87b4d76f414025975a4a71e058c0f726e19dd76f4140b423303171e058c06f9406c8e16f4140
  bbox:
  - -99.50712
  - 34.8737676
  - -99.5069087
  - 34.8740805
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000520 — Hotel Franklin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed.

## Evidence

1929 five-story red brick Renaissance Revival hotel, 51x112 ft, limestone trim, narrow south primary facade with three bays floors 2-5, centered ground entry, coffee-shop entry in one-story west section, scalloped limestone cornice, stone belts, 1/1 windows, east elevation ten windows per upper floor, elevator penthouse on west roof with neon Hotel Franklin sign, smokestacks. Photos viewed (south/east and west/north).

## Match decision

Chosen candidate 0 score 35.0 dist 5.0m area 643.1m2 (main block + one-story west section), margin 11.7 over 1808m2 neighbour rejected as oversize. Chosen GERS `603efc0b-9439-4e26-b39b-d2cf88551069` v2, score 35.0, dist 5.0 m, area 643.1 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-99.50701435, 34.87392405), never the NRHP point (-99.50685602899995, 34.87396889200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

Heights eave 17.0 m / total 18.2 m from story count and photo proportion. Palette wall [0.55, 0.33, 0.28, 1], roof [0.42, 0.4, 0.38, 1], accent [0.8, 0.75, 0.66, 1], texture brick. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 07000520

Scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: ground floor blank: documented storefront/coffee-shop entry in one-storey west section and south ground openings missing; penthouse/neon sign slab weak
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Five-storey red-brick block 14.5x34m vs documented 51x112ft, south three bays, east ten windows/floor, limestone cornice/belts, west one-storey section all match photos. Regression/detail: upper windows regular 1/1 rhythm, chimneys present, sign lettering correctly absent; sign slab height exceeds README total.
