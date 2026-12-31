---
nrhp_ref: '82000314'
name: Jacob Tueller Jr. House
state: idaho
county: bear-lake
city: Paris
address: 75 S. 1st East
gers_id: df69d243-5583-49ed-bf18-576dc9c00912
overture_version: 2
status: finished
held_reason: null
lon: -111.3976485
lat: 42.22538375
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000314
sculpt: sculpt.py
anchor:
  lon: -111.3976485
  lat: 42.22538375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003dd68c0c72d95bc0b5c189e8d71c45403dd68c0c72d95bc025cd1fd3da1c45409b90d61874d95bc0f54883dbda1c45409b90d61874d95bc0b5c189e8d71c45403dd68c0c72d95bc0b5c189e8d71c4540
  bbox:
  - -111.397711
  - 42.225339
  - -111.397586
  - 42.225429
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 82000314 — Jacob Tueller Jr. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mansarded I-cottage one-and-a-half stories, one room deep, central entry flanking windows; masonry stuccoed over, outset overdoor shaped-shingle gable, gabled rear ell, hip-roofed glassed porch right rear; double-eaved profile, stone quoins, brick segmental arches, roundheaded dormers with curvilinear brackets/discs, two-over-two sash. Photo from northwest (west facade).

## Match decision

Nearest df69d243 v2 dist8.7m area102m2 bbox10.3x9.9; main+rear ell+glass porch fit, point east in 1st East. Next candidate 39m rejected.
Candidate df69d243-5583-49ed-bf18-576dc9c00912 v2 score 31.3 dist 8.7m area 101.9m2.
Anchor = footprint ring vertex-mean (-111.3976485, 42.22538375), never the NRHP point
(-111.39748100799994, 42.225373148000074).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.8 m / total 7.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Stucco over masonry; quoins/arch trim simplified, glass porch as glazed panels.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Side/rear elevations are blank cream volumes; rear ell and glassed porch massing is muddled with a floating column
footprintProblem: none

West front is recognisable: true two-slope mansard, two round-headed dormers, centred entry with shaped overdoor gable and flanking arched windows; footprint 102 m2 fits without slab. Stucco walls render flat cream with no quoins/arch trim legibility, side/rear openings are single cross-grid windows, and mansard end/rear ell forms merge into pyramids. Below pass mean.

Fix round (stage-5, candidate byte-identical, no stage-4): side/rear openings added; glassed porch as dark glazed panels with mullion posts (hip roof restored); stone quoins stacked at west corners; entry deck+beam so overdoor columns no longer float; stucco deepened for trim contrast; plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/4/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Stucco deepened tan vs white in photo; mansard end/rear ell forms merge into pyramids
footprintProblem: none
Fixes verified: side/rear openings added, glassed porch as dark glazed panels with mullion posts and hip roof, stone quoins at west corners, entry deck/beam ending floating columns, plain sash. West front two-slope mansard, round-headed dormers, centred entry with overdoor gable and flanking arched windows recognisable; 102 m2 footprint fits.
