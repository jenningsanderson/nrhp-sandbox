---
nrhp_ref: '83000266'
name: Latham Bungalow
state: idaho
county: bear-lake
city: Paris
address: 152 S. 1st, East
gers_id: 32432a4e-4027-4b8e-8720-990f8673a37d
overture_version: 2
status: finished
held_reason: null
lon: -111.3985135
lat: 42.2237945
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000266
sculpt: sculpt.py
anchor:
  lon: -111.3985135
  lat: 42.2237945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b75ed38382d95bc0e2b034f0a31c45402463b5f97fd95bc0e2b034f0a31c45402463b5f97fd95bc06fd575a8a61c4540b75ed38382d95bc06fd575a8a61c4540b75ed38382d95bc0e2b034f0a31c4540
  bbox:
  - -111.398591
  - 42.223753
  - -111.398436
  - 42.223836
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

# 83000266 — Latham Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"rectangular cottage of rusty yellow-brown brick, with a wood-sided, bed-molded gable and an outset hipped porch on battered, squared Greek Doric wood posts"; porch centered nearly facade width, triple sash in gable, concrete sills/lintels, transomed entry slightly left of center, corbelled brick chimney left of ridge. Photo view from southeast; facade east on S 1st East.

## Match decision

Nearest candidate 4.7m, 12.8x9.2m area117.2m2; depth west from east facade fits. Others >370m rejected.
Anchor = footprint ring vertex-mean (-111.3985135, 42.2237945), never the NRHP point
(-111.39837963999997, 42.223748906000026).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.3 m / total 6.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.42, 0.3, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Diamond/lozenge upper lights not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Diamond/lozenge upper lights omitted; porch posts plain
footprintProblem: none
East facade matches photo: rusty yellow-brown brick, wood gable with triple sash, outset hipped porch nearly facade-wide on squared posts, entry and flanking windows, chimney left of ridge. Footprint depth west from the east facade is consistent.
