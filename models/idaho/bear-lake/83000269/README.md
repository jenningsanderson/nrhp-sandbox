---
nrhp_ref: '83000269'
name: Nye, James, House
state: idaho
county: bear-lake
city: Paris
address: E. 1st, South
gers_id: 16c9ffb9-3f49-44f7-ab37-09110762e3e8
overture_version: 1
status: held
held_reason: awaiting independent judge
lon: -111.3969735
lat: 42.227138499999995
eave_height_m: 4.7
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000269
sculpt: sculpt.py
anchor:
  lon: -111.3969735
  lat: 42.227138499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000036c8242367d95bc01b800d88101d454036c8242367d95bc07ea99f37151d45404128efe368d95bc07ea99f37151d45404128efe368d95bc01b800d88101d454036c8242367d95bc01b800d88101d4540
  bbox:
  - -111.397027
  - 42.227067
  - -111.39692
  - 42.22721
publishable: true
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 83000269 — Nye, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-a-half story shiplap frame, tee-shaped sections, "one-story half-hexagonal bay with two-over-two sash windows and a modestly balustraded balcony above" on narrow street end, wall dormers either side of front wing, enclosed shed entry porch left, one-story gabled ell, hip-and-ridge rear section, seven outbuildings also nominated. Photos from northwest/east.

## Match decision

Nearest candidate 2.8m, 8.8x15.8m area139.4m2; tee house fits outline, outbuildings outside it. 237.8m2 candidate 8.7m east rejected.
Anchor = footprint ring vertex-mean (-111.3969735, 42.227138499999995), never the NRHP point
(-111.39688611799994, 42.22713142300006).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 4.7 m / total 8.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Outbuildings not modelled; complex rear additions simplified to tee/ell masses.
Mapillary not used — NPS text/photos were sufficient.
