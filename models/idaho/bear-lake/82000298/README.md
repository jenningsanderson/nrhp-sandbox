---
nrhp_ref: '82000298'
name: Rich, William L., House
state: idaho
county: bear-lake
city: Paris
address: 34 W. 2nd, South
gers_id: 145e496a-7584-4c05-992a-111e947c1f02
overture_version: 2
status: finished
held_reason: null
lon: -111.402968625
lat: 42.22283475
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000298
sculpt: sculpt.py
anchor:
  lon: -111.402968625
  lat: 42.22283475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000009336dffcad95bc026361fd7861c4540f1f09e03cbd95bc0a8e0f082881c454044317903ccd95bc0d8648d7a881c45408cf7e3f6cbd95bc0f94d61a5821c454040c23060c9d95bc0c9c9c4ad821c454028806264c9d95bc08672a25d851c4540cf68ab92c8d95bc08672a25d851c4540cf68ab92c8d95bc0c72de6e7861c454009336dffcad95bc026361fd7861c4540
  bbox:
  - -111.403077
  - 42.222737
  - -111.402867
  - 42.222916
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 82000298 — Rich, William L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

William L. Rich house 1885 34 W 2nd South: two-story frame Western Colonial classical box, low hipped roof square plan one-story hipped kitchen ell rear, three evenly-spaced bays front one broad two narrow deep, wide shiplap molded heads, broad wooden quoins all elevations, 2/2 sash main entrance left front oval transom, three corbelled interior chimneys, hip-roofed porch blocky posts crosses facade (1920s). Photo front.

## Match decision

Point-in chosen 145e496a v2 score90.0 dist0.0 area234m2 17.3x19.9m L-outline incl ell/porch; main box+ell modelled within.
Anchor = footprint ring vertex-mean (-111.402968625, 42.22283475), never the NRHP point
(-111.40303872199996, 42.22278694500005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.2 m / total 8.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.76, 0.7, 0.6, 1], roof [0.38, 0.35, 0.32, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Ell extent from outline; original small porch/balcony superseded by documented 1920s porch in photo.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000298

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: The one-story rear kitchen ell is a blank cream block with a pyramid hip, and the wooden quoins are exaggerated blocks.
footprintProblem: none

Two-story Western Colonial box is correct: low hipped roof, square plan, three evenly-spaced front bays with entrance at left front and oval transom, hip-roofed porch on blocky posts crossing the facade, wide shiplap texture and three corbelled chimneys. Point-in-footprint L-outline including ell/porch is filled by the model. Side bay rhythm is regularised but plausible.
