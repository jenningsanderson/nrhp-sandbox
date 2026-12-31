---
nrhp_ref: '82000285'
name: Low, Morris, Bungalow
state: idaho
county: bear-lake
city: Paris
address: 48 W. Center St.
gers_id: 2363049e-ce20-4c5e-9a1a-3fbce745ef0e
overture_version: 2
status: finished
held_reason: null
lon: -111.4024845
lat: 42.2272665
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000285
sculpt: sculpt.py
anchor:
  lon: -111.4024845
  lat: 42.2272665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c7d8092fc1d95bc0a87004a9141d4540c7d8092fc1d95bc04c89247a191d4540077aa86dc3d95bc04c89247a191d4540077aa86dc3d95bc0a87004a9141d4540c7d8092fc1d95bc0a87004a9141d4540
  bbox:
  - -111.402553
  - 42.227193
  - -111.402416
  - 42.22734
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 82000285 — Low, Morris, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Morris Low bungalow 48 W Center 1907: one-story square-shingled, low hipped roof exposed rafters, inset porch crossing facade on squat Tuscan columns/pedestals with molded frieze, gabled dormer triple segmented lights, right-of-centre entry windows either side large central pane segmented sides, hip-roofed back porch west, corbelled brick chimney west. Photo from south.

## Match decision

Point-in chosen 2363049e v2 score90.0 dist0.0 area184m2 11.3x16.4m; long NS plan with front porch converges.
Anchor = footprint ring vertex-mean (-111.4024845, 42.2272665), never the NRHP point
(-111.40252201499999, 42.227291868000066).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.4 m / total 5.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.55, 0.45, 1], roof [0.32, 0.3, 0.28, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Side/rear bay counts from photo proportion; segmented lights modelled plain dark.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000285

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Facade windows are oversized plain black slabs and the west back porch is a solid cream box instead of an open hip-roofed porch on posts.
footprintProblem: none

South facade reads correctly against the photo: low hipped roof, inset porch crossing the facade on squat columns with pedestals, gabled dormer with triple lights, entry with windows either side, and corbelled west chimney. Point-in-footprint long plan converges. Shingle texture is brownish clapboard-like rather than square shingles and dormer/porch trim is cream, but massing, features and footprint are sound.
