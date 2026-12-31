---
nrhp_ref: '83000258'
name: Smith, Nathan, House
state: idaho
county: ada
city: Boise
address: Broadway and Targhee
gers_id: 630c5376-9913-4e6e-943a-776753188cd3
overture_version: 2
status: held
held_reason: awaiting independent judge
lon: -116.19429099999999
lat: 43.5821245
eave_height_m: 4.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000258
sculpt: sculpt.py
anchor:
  lon: -116.19429099999999
  lat: 43.5821245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ba111615710c5dc08fff024180ca4540b0ff3a376d0c5dc08fff024180ca4540b0ff3a376d0c5dc0d44334ba83ca4540a31d37fc6e0c5dc0d44334ba83ca4540a31d37fc6e0c5dc0bce7c07284ca45402cb98ac56f0c5dc0bce7c07284ca45402cb98ac56f0c5dc0753bfbca83ca4540ba111615710c5dc0753bfbca83ca4540ba111615710c5dc08fff024180ca4540
  bbox:
  - -116.194402
  - 43.582039
  - -116.194166
  - 43.582167
publishable: true
footprint_problem: none
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 83000258 — Smith, Nathan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

one-and-a-half-story shingled colonial, large laterally oriented gable roof covering enclosed space except large porch-dormer front centre and rear sleeping porch, gables/dormer shaped shingles lower story cobblestones, double pent eaves on scroll modillions, dimple windows with curved hoods, one-story beveled side bays under pent extensions, diamond attic lights, dormer open porch broad segmental-arched opening on squared Tuscan posts with oval side openings and balustrade, inset front porch cobble battered supports, two later brick chimneys. Photo view from southeast. Fire-damaged with demolition permit sought in recent reporting; footprint still present in Overture 2026-12-16, modelled as extant at footprint date.

## Match decision

Chosen 630c5376 dist2.9 area234m2 19.1x14.2m with rear porch notch; northern candidates rejected as across Targhee. Hence none.
Anchor = footprint ring vertex-mean (-116.19429099999999, 43.5821245), never the NRHP point
(-116.19437895199997, 43.582173054000066).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.2 m / total 9.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.46, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Cobble lower story as roof-tone walls (two-tone split); diamond lights as plain small sash.
Mapillary not used — NPS text/photos were sufficient.
