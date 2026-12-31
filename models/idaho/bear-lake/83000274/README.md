---
nrhp_ref: '83000274'
name: Shepherd Bungalow
state: idaho
county: bear-lake
city: Paris
address: 55 W. 1st, North
gers_id: 0e7b479a-592e-40e3-8013-1f1a4d2c3858
overture_version: 1
status: held
held_reason: awaiting independent judge
lon: -111.40241075
lat: 42.2287155
eave_height_m: 3.1
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000274
sculpt: sculpt.py
anchor:
  lon: -111.40241075
  lat: 42.2287155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000008aef204c2d95bc05e68aed3481d454008aef204c2d95bc03c2eaa45441d45408046e9d2bfd95bc03c2eaa45441d4540802c4487c0d95bc05e68aed3481d454008aef204c2d95bc05e68aed3481d4540
  bbox:
  - -111.402467
  - 42.228646
  - -111.402333
  - 42.228785
publishable: true
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 83000274 — Shepherd Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"small cottage of bungaloid character, rectangular main block, narrow end facing north, roof hipped over exposed rafters from a front-to-back ridgebeam. Lateral ell at left rear matching slightly lower hip-and-ridge roof. Entry porch inset at left front single battered Doric column"; clapboard, concrete foundation, battered peaked-lintel frames, segmented upper lights. Photo view from southeast.

## Match decision

Point-in chosen trapezoid area142.5m2 score90 dist0; main block+rear ell inset within trapezoid, remainder plinth. Nearby small candidates rejected as outbuildings.
Anchor = footprint ring vertex-mean (-111.40241075, 42.2287155), never the NRHP point
(-111.40240968799998, 42.22868822500004).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.1 m / total 6.1 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Peaked lintels/segmented lights simplified to plain sash with trim lintels.
Mapillary not used — NPS text/photos were sufficient.
