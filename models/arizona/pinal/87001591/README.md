---
nrhp_ref: '87001591'
name: Manjarres House
state: arizona
county: pinal
city: Florence
address: 203 Silver St.
gers_id: 9bd96889-d60c-4e2a-9772-35ad2fc9f533
overture_version: 4
status: finished
held_reason: null
lon: -111.3810581
lat: 33.0348728
eave_height_m: 3.2
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001591
sculpt: sculpt.py
anchor:
  lon: -111.3810581
  lat: 33.0348728
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006875728662d85bc0e05e3efe778440402c9ca4f963d85bc0c91c700278844040b53a94fc63d85bc03b26416e7584404027b4f68862d85bc053680f6a758440406875728662d85bc0e05e3efe77844040
  bbox:
  - -111.3811027
  - 33.0348332
  - -111.3810135
  - 33.0349124
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 87001591 — Manjarres House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Sonoran/Late Transitional adobe house c.1864/1890s, inventory form in Photos PDF + Section 7 style discussion: 1 story, 30x20 ft, adobe stucco, hip roof metal sheathing (pitched roof added c.1931 over flat roof), exposed rafters, wood double-hung windows, central wood-panel entry, porch enclosed, stone foundation. Photo: low hip roof, plain stucco, central door. Inventory address 703 Silver vs NRIS 203 Silver - opposite Lorona house at 704.

## Match decision

Chosen GERS `9bd96889-d60c-4e2a-9772-35ad2fc9f533` v4, score 35.3, dist 4.7 m,
area 72 m², sources Microsoft ML Buildings, USGS Lidar, margin 9.3 over next
candidate (score 26.0, 161 m²).
awaiting judge; address discrepancy 703 (inventory) vs 203 (NRIS) flagged. Anchor = footprint ring vertex-mean (-111.3810581, 33.0348728), never the NRHP point
(-111.38105123599996, 33.03479054500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 89.6°,
   modelled extent 8.8×8.2 m, front -u), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.85, 0.76, 0.62, 1] / roof [0.6, 0.62, 0.62, 1] / accent [0.36, 0.28, 0.2, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.2 m /
total 4.8 m from nomination form, photo proportion and Overture height
3.4. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge review — 87001591 Manjarres House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: openings somewhat sparse/messy in render and address discrepancy (703 inventory vs 203 NRIS) remains flagged, but form matches
footprintProblem: none

## Critique
Low hip metal roof over plain stucco adobe, central wood-panel entry, enclosed porch and 8.8x8.2 m extent match photo and 30x20 ft inventory; footprint 72 m2, score 35.3/dist 4.7 m, margin 9.3. Exposed rafters not legible and side windows thin, but no defining feature is contradicted.

## Regression / detail check
Windows regular enough; silhouette low hip correct, no chimney/dormer/signage expected or invented.
