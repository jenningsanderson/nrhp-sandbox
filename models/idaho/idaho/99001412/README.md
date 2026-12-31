---
nrhp_ref: '99001412'
name: Blue Fox Theatre
state: idaho
county: idaho
city: Grangeville
address: 116 W. Main St.
gers_id: b574a334-1206-4c79-8bd9-814ec9a1c234
overture_version: 3
status: finished
held_reason: null
lon: -116.12025105000001
lat: 45.92557375
eave_height_m: 7.6
total_height_m: 11.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001412
sculpt: sculpt.py
anchor:
  lon: -116.12025105000001
  lat: 45.92557375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ecb71be9b1075dc0adcdb51e74f646406b8313d1af075dc031d527147df64640b7cfcf79b2075dc0907b04487ef646403804d891b4075dc00b74925275f64640ecb71be9b1075dc0adcdb51e74f64640
  bbox:
  - -116.1203961
  - 45.9254187
  - -116.120106
  - 45.9257288
footprint_problem: none
publishable: true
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

# 99001412 — Blue Fox Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos from north viewed: two-story Spanish Colonial Revival theatre, brick with applied stucco, flat-topped hipped red-tile roof, decorative parapet over entry, triangular marquee and vertical tower (lettering not modelled), recessed ticket booth center with double doors each side, retail spaces flanking with glazed display areas, double arch outlined in brick above entry with four narrow arched windows, recessed double-arched window over each retail space, east elevation two sets of double-arched second-story windows, rear two exit doors.

## Match decision

Chosen GERS b574a334-1206-4c79-8bd9-814ec9a1c234 v3, score 90.0, dist 0.0 m, area 420.0 m2, Overture 2026-12-16.0. Point-in-footprint score 90; 420 m2 rectangle 31.8x13.2 m converging with theatre block; footprint problem none.
Anchor = footprint ring vertex-mean (-116.12025105000001, 45.92557375), never the NRHP point
(-116.12025017899998, 45.925482043000045).
Footprint problem: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 72°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 7.6 m / total 11.95 m from nomination form,
documented dimensions and photo proportion.
Wall [0.82, 0.78, 0.7, 1], roof [0.48, 0.24, 0.16, 1], accent [0.08, 0.11, 0.14, 1], texture stucco.
Gaps: Neon/marquee lettering omitted; west elevation abuts neighbour, plain.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Spanish Colonial facade double-arch and decorative parapet are flattened/absent above the marquee
footprintProblem: none
