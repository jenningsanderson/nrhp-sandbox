---
nrhp_ref: 01000568
name: Empire School
state: idaho
county: minidoka
city: Rupert
address: 300 South 50 East
gers_id: 06bbb872-16de-4539-be93-e06d7042e9d0
overture_version: 4
status: finished
held_reason: null
lon: -113.658017625
lat: 42.5759145
eave_height_m: 4.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000568
sculpt: sculpt.py
anchor:
  lon: -113.658017625
  lat: 42.5759145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009da3e9471e6a5cc09d989aa9b549454051853fc31b6a5cc0f66dd27eb5494540ced435a41b6a5cc030325c78b9494540509374281e6a5cc0d75c24a3b94945409da3e9471e6a5cc09d989aa9b5494540
  bbox:
  - -113.6580982
  - 42.5758513
  - -113.6579371
  - 42.5759777
publishable: true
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
footprint_problem: none
---

# 01000568 — Empire School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 1.5-story 40x44ft vernacular/Craftsman school, concrete foundation, first story smooth concrete block with rusticated corner quoins, upper half-story clapboard, north main elevation centered enclosed projecting entry porch with pair of 5-panel doors, no first-story north windows, four paired double-hung sash in north gable, east/west side rows of six 1/1 sash offset rear with concrete lintels/sills (east small square stair window front-high, west single standard window front), rear two first-floor doors + offset second-floor door with small balcony + small windows, wood-shingle gabled roof, brick chimney near rear peak, bell cupola near front peak (bell missing), bracketed shallow eaves. Photos 1-2 viewed (front+side looking SW, rear looking N).

## Match decision

Top candidate score 38.4, dist 1.6 m, area 169.2 m2, Overture height 5.13 m; 12.6x13.4 m outline matches nomination 40x44 ft (12.2x13.4 m). Chosen GERS `06bbb872-16de-4539-be93-e06d7042e9d0` v4, score 38.4,
dist 1.6 m, area 169.2 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-113.658017625, 42.5759145), never the NRHP point
(-113.65792179799996, 42.575909101000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.6×13.4 m block(s) on footprint axes
   (u at -2.6°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupola
   as documented; lettering not modelled.

Heights eave 4.7 m / total 7.6 m from nomination form and
photo proportion. Palette wall [0.82, 0.78, 0.7, 1], roof [0.42, 0.36, 0.3, 1], accent [0.55, 0.52, 0.48, 1],
texture clapboard. Gaps: unseen elevations follow the documented rhythm;
approximations flagged in sculpt.py comments. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Independent judge — 01000568

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
from four azimuths (own z-buffer render; wall texture has no baseColorFactor,
so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE constants) and
compared against Section 7 text and Photos sheet in cache-wave1-additions.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Bell cupola is a solid squat box with pyramid cap, not the open bell chamber in Photo 1, and bracket rows read as regular pegs on every eave; north gable shows two wide windows rather than four distinct paired sash.
footprintProblem: none — 12.6x13.4m/169.2m2 outline at 1.6m, score 38.4, matches nomination 40x44ft; entry porch fitted inside outline

1.5-story gabled massing, centered enclosed north entry porch with no first-story
north windows, six-window side rows offset rear plus east small stair / west
standard front window, rear two doors + offset upper door with balcony, rear
chimney and front cupola all read correctly vs Section 7/Photos 1-2. Concrete-block
first story (accent 0.55 grey) is darker than the light block in photos and the
chimney is accent-grey, not brick; clapboard upper story and brown wood-shingle
roof are right. Rusticated corner quoins not distinct.
