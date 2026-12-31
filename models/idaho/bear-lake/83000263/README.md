---
nrhp_ref: '83000263'
name: Grimmett, Orson, Bungalow
state: idaho
county: bear-lake
city: Paris
address: 28 W. 2nd, North
gers_id: 92888a0b-afd3-4ee2-ac94-c14bf60743d4
overture_version: 2
status: held
held_reason: awaiting independent judge
lon: -111.40229766666666
lat: 42.231491
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000263
sculpt: sculpt.py
anchor:
  lon: -111.40229766666666
  lat: 42.231491
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004548ddcebed95bc055dae21a9f1d45404548ddcebed95bc024eeb1f4a11d45408d28ed0dbed95bc024eeb1f4a11d45408d28ed0dbed95bc0170caeb9a31d45408bc058dfc0d95bc07157af22a31d45408bc058dfc0d95bc055dae21a9f1d45404548ddcebed95bc055dae21a9f1d4540
  bbox:
  - -111.402397
  - 42.231418
  - -111.402225
  - 42.231559
publishable: true
footprint_problem: none
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 83000263 — Grimmett, Orson, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"pair of front-facing gables on its entrance end, the subsidiary one covering an outset porch at left"; porch low clapboard walls, entrance left of center, box bay shed roof right front and right side, small gabled ell left with screened porch, shed dormer, bargeboards/purlins. Photo view from southwest.

## Match decision

Point-in chosen L outline area170.4m2 score90 dist0, 14.2x15.6m bbox; bungalow+porch+bays converge. East candidate 11.4m away rejected.
Anchor = footprint ring vertex-mean (-111.40229766666666, 42.231491), never the NRHP point
(-111.40224589799999, 42.231525754000074).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.3 m / total 6.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Screened ell fenestration simplified; purlin ends indicated by band only.
Mapillary not used — NPS text/photos were sufficient.
