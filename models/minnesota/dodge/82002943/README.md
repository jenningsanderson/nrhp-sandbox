---
nrhp_ref: '82002943'
name: Leuthold, Jacob, Jr., House
state: minnesota
county: dodge
city: Kasson
address: 108 2nd Ave., NW
gers_id: aa819f40-c281-4b32-9150-1e997b8746ee
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.75035865
lat: 44.03103606
eave_height_m: 8.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002943.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002943.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002943
sculpt: sculpt.py
anchor:
  lon: -92.75035865
  lat: 44.03103606
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b081be3e043057c05610035dfb0346403ed4111b073057c0d9c00c7cfb034640738baf2c073057c00af5f411f8034640683f5244063057c010fae307f80346401541f740063057c051a1bab9f8034640629923d0053057c0d423b2b4f803464015b7c0d4053057c05d972bcdf703464045589e51043057c0bd9f64bcf7034640b081be3e043057c05610035dfb034640
  bbox:
  - -92.7504379
  - 44.0309978
  - -92.7502591
  - 44.0311122
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002943 — Leuthold, Jacob, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Large three-story wood-frame Queen Anne house with Colonial Revival details, hip roof and cross gables, tall red-brick chimney on south facade, one-story stone porch across west (front) facade terminating in round corner projection (paired Tuscan columns/balustrade removed), large gabled front dormer with balustraded balcony, 1-over-1 sash, Palladian window in south gable, large round-arch stair window north; photo shows wraparound porch/balcony, dormers, light siding.

## Match decision

Chosen GERS `aa819f40-c281-4b32-9150-1e997b8746ee` v1, score 36.2, dist 3.8 m,
area 162.3 m², margin 20.8 over next candidate, sources ['OpenStreetMap'],
evidence ['dist 3.8m']. Anchor = footprint ring vertex-mean
(-92.75035865, 44.03103606), never the NRHP point (-92.75048390699999, 44.03105368000007).
Identity confidence / flags: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 8.4 m / total 11.4 m from nomination form and photo
proportion. Palette wall [0.9, 0.87, 0.78, 1], roof [0.35, 0.34, 0.36, 1], accent/trim [0.55, 0.3, 0.24, 1],
texture clapboard. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 82002943

Scores: 3/3/4/3/4 = 3.4
Verdict: HELD
Largest discrepancy: front gabled dormer with balustraded balcony and wraparound stone porch read weakly; roof/porch proportions are heavy and simplified
footprintProblem: none

Section 7/photos: large three-story wood-frame Queen Anne/Colonial Revival, hip roof/cross gables, tall red-brick south chimney, one-story stone porch across west front terminating in round corner projection, large gabled front dormer with balustraded balcony, 1-over-1 sash, Palladian south gable window, round-arch north stair window, light siding. Model codes prism footprint, hip+cross gable, porch slab/columns/rail, round corner cylinder, dormer+rail, Palladian arch, north arch and red chimney, but render porch/dormer are thin/hidden and eave height makes walls squat under roof. Match 36.2/3.8m, footprint area plausible. Regression/detail: windows regular, chimney silhouette strong, dormer/porch details present in code but under-scaled visually.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
