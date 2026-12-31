---
nrhp_ref: '82000311'
name: John Sutton House
state: idaho
county: bear-lake
city: Paris
address: 140 Main St.
gers_id: 26ad0f32-0bd9-4fde-8a30-67ec60353d80
overture_version: 2
status: finished
held_reason: null
lon: -111.401437
lat: 42.223981
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000311
sculpt: sculpt.py
anchor:
  lon: -111.401437
  lat: 42.223981
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d61f6118b0d95bc062bf27d6a91c4540d61f6118b0d95bc0842d76fbac1c4540ec134031b2d95bc0842d76fbac1c4540ec134031b2d95bc062bf27d6a91c4540d61f6118b0d95bc062bf27d6a91c4540
  bbox:
  - -111.401501
  - 42.223933
  - -111.401373
  - 42.224029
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

# 82000311 — John Sutton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-a-half story shiplap I-house, side-facing gables, long side and outset entry porch parallel to street; stone foundation, porch hip-and-ridge roof on four posts sheltering pair of doors east wall left/right of center, sash either side; front secondary gable centered above porch with balcony door; two windows down/one up south end, one down left-of-center and gable window north; one-story square cabin ell centered rear ridge perpendicular, woodshed left rear intersection; two interior chimneys close together mid-ridge. Photo from east.

## Match decision

Nearest 26ad0f32 v2 dist7.1m area112m2 10.6x10.6; depth = porch+main+rear cabin, length fits I-house. Point east in Main St. Sleight cabin candidate south rejected.
Candidate 26ad0f32-0bd9-4fde-8a30-67ec60353d80 v2 score 32.9 dist 7.1m area 112.0m2.
Anchor = footprint ring vertex-mean (-111.401437, 42.223981), never the NRHP point
(-111.40128888499999, 42.223918869000045).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 4.6 m / total 7.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.55, 0.48, 0.4, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Corbel-tab eave ornament and spear purlins simplified; balcony not extant, door only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: East porch/secondary-gable assembly reads as an overscaled tower from south/north; rear woodshed volume plain cream
footprintProblem: none

East front matches photo well: I-house, outset porch on posts, pair of doors, flanking sash, centred secondary gable with balcony door, two mid-ridge chimneys, footprint 112 m2 filled without slab. Side/rear openings are sparse, windows carry invented cross grids, wall colour is dark weathered brown, and porch/gable/chimney scale muddles end elevations. Below pass mean.

Fix round (stage-5, candidate byte-identical, no stage-4): woodshed in wall material with openings; secondary gable slimmed/shallower and porch roof lowered so end elevations read less tower-like; chimneys slimmed; shiplap lightened; side/rear openings added; plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Secondary front gable underscaled vs photo; gable herringbone UVs and weathered-brown shiplap
footprintProblem: none
Fixes verified: woodshed in wall material with openings, secondary gable slimmed and porch roof lowered, chimneys slimmed, shiplap lightened, side/rear openings added, plain sash. East I-house front with outset porch on posts, pair of doors, flanking sash and balcony door matches photo; 112 m2 footprint filled.
