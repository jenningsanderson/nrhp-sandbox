---
nrhp_ref: '82000248'
name: Stephan, Louis, House
state: idaho
county: ada
city: Boise
address: 1709 N. 18th St.
gers_id: f2884a65-d97d-479f-bb33-abc7dc9e413d
overture_version: 2
status: finished
held_reason: null
lon: -116.2111355
lat: 43.6349485
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000248
sculpt: sculpt.py
anchor:
  lon: -116.2111355
  lat: 43.6349485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f3aace6a810d5dc09088299144d14540f3aace6a810d5dc05e9cf86a47d1454033182312850d5dc05e9cf86a47d1454033182312850d5dc09088299144d14540f3aace6a810d5dc09088299144d14540
  bbox:
  - -116.211247
  - 43.634905
  - -116.211024
  - 43.634992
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

# 82000248 — Stephan, Louis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

single-story bungalow, front-facing gabled roof single front-to-rear ridge, rectangular plan except small square living-room bay rear of exterior brick chimney near front right, exposed rafters, figure-four brackets, entrance centred in inset porch crossing facade behind four blocky battered posts, triple rectangular attic windows in shingled gable, narrow clapboards, 29-by-55ft plan. Photo view from east-northeast.

## Match decision

Point-in f2884a65 score90 dist0 area173m2 18.0x9.6m vs documented 16.8x8.8m plus porch/bay; neighbours 00f5269c/5e1a60a5 rejected as adjacent houses. Hence none.
Anchor = footprint ring vertex-mean (-116.2111355, 43.6349485), never the NRHP point
(-116.21109254499999, 43.63496379400004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.4 m / total 6.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.64, 0.52, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Porch screening not modelled; rear porch simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000248 Stephan, Louis, House (stage-3)
Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Side fenestration is sparse single units and square living-room bay/exposed rafters are barely legible; clapboard renders tan-brown.
footprintProblem: none
Evidence: NPS/photo: single-story bungalow front-to-rear gable, 29x55 ft, inset porch four battered posts, triple attic windows shingled gable, exterior brick chimney, narrow clapboards. Render: mass, porch, triple attic lights and chimney credible, footprint 173 m2 close; front glazing dark slabs, brackets absent. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: front porch glazing is oversized blue slabs and exposed rafters/figure-four brackets remain token
footprintProblem: none
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (clapboard mean [0.82,0.77,0.66]) at az45/225 against the NPS photo. Front-to-rear gable, inset porch on battered posts, triple attic lights, exterior chimney and side bay match the documented 29x55 ft bungalow.
