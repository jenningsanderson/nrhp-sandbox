---
nrhp_ref: '86000792'
name: El Paso and Southwestern Railroad Passenger Depot--Douglas
state: arizona
county: cochise
city: Douglas
address: Fourteenth St. and H Ave.
gers_id: d2509302-17f6-4896-946d-2be2b1b777a3
overture_version: 2
status: finished
held_reason: null
lon: -109.55658853
lat: 31.34926483
eave_height_m: 8.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000792.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000792.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000792
sculpt: sculpt.py
anchor:
  lon: -109.55658853
  lat: 31.34926483
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000004e113baea1635bc09e5dbef561593f40292ca7f397635bc096c5692d71593f40c477071d99635bc0f1f109d979593f40a0c1a6cea3635bc0894a7e1f69593f40067646a5a2635bc02e1ede7360593f404e113baea1635bc09e5dbef561593f40
  bbox:
  - -109.556873
  - 31.349128
  - -109.5561494
  - 31.3495155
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

# 86000792 — El Paso and Southwestern Railroad Passenger Depot--Douglas

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1913 Beaux Arts depot: central 2-story block 59x112ft, open porticos 52x57ft at each end with 3-arch arcades (nine elliptical arches each), beige brick + terra cotta, truncated hip clay-tile roof around flat centre with large hemispherical dome/skylight, entablature and capped parapet. Photos 1-3 viewed. Now Douglas Police Department (Overture name).

## Match decision

Chosen GERS `d2509302-17f6-4896-946d-2be2b1b777a3` v2, score 35.7, dist 4.3 m,
area 1097.7 m², name 'Douglas Police Department', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 35.7 dist 4.3m area 1097.7m2, 68.2x16.1m; name is later use of same building.
Anchor = footprint ring vertex-mean (-109.55658853, 31.34926483), never the NRHP point
(-109.55638530499999, 31.34949387300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 68.2×16.1 m on footprint axes
   (u at -155.6°, offset (-9.3,-2.7) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

Heights eave 8.0 m / total 11.2 m from nomination form and photo proportion.
Wall [0.84, 0.76, 0.64, 1], roof [0.66, 0.36, 0.25, 1], accent [0.88, 0.84, 0.76, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 86000792 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: end porticos are solid walls with arch windows rather than open 3-arch arcades (nine elliptical arches each)
footprintProblem: none

## Critique
Central 2-storey block, lower end porticos, truncated hip clay-tile roof, central dome/skylight, entablature bands and beige brick/terra-cotta palette match nomination/photos; overall length converges with documented central+portico dimensions. Dome cone is a little pointed, openings regular but portico openness is missing.

## Regression/detail check
Dome is correctly hemispherical in intent (slightly conical), arches regular, no signage invented; portico silhouette is main detail gap.
