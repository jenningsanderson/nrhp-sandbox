---
nrhp_ref: '82000301'
name: Shepherd, Earl, Bungalow
state: idaho
county: bear-lake
city: Paris
address: 104 Center St.
gers_id: e6c62e54-97af-4c67-9dc0-6dfcda67b8ce
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4042765
lat: 42.2270975
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000301
sculpt: sculpt.py
anchor:
  lon: -111.4042765
  lat: 42.2270975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c8b1f50ce1d95bc0c26856b60f1d454082531f48ded95bc0c26856b60f1d454082531f48ded95bc01a187959131d4540c8b1f50ce1d95bc01a187959131d4540c8b1f50ce1d95bc0c26856b60f1d4540
  bbox:
  - -111.404361
  - 42.227042
  - -111.404192
  - 42.227153
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000301 — Shepherd, Earl, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Earl Shepherd bungalow early-20th 104 Center facing south hill site: lateral rectangular shiplap block low-pitched side gables exposed rafters figure-four brackets clothes-pin bargeboards, lower front gables over outset sunporch left and entry porch right over basement garage half above ground east end, lean battered rock pillars slab caps, west gabled entry porch/shed bay, two interior chimneys. Photo front.

## Match decision

Assumptive nearest chosen e6c62e54 v2 score32.1 dist7.9m area171m2 13.9x12.4m (score<34, <=25m); identity unsure-match.
Anchor = footprint ring vertex-mean (-111.4042765, 42.2270975), never the NRHP point
(-111.40409589299998, 42.227061168000034).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.4 m / total 5.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.78, 0.72, 0.62, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Sunporch/entry left-right as photo; garage level simplified to facade opening.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000301

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity is unproven: the match is an assumptive nearest footprint 7.9 m from the NRHP point with no point-in confirmation.
footprintProblem: unsure-match

Lateral rectangular bungalow with low side gables, lower front gables over outset sunporch and entry porch over the basement garage, shiplap texture and two chimneys follows Section 7; sunporch lights are black slabs, rock pillars are simplified cream posts, and the west elevation is blank cream. Unsure-match caps the verdict.

## Fix round (stage-5)

Sunporch, front gables and west shed/bay in wall material instead of blank cream; sunporch lights reduced to framed sash; basement garage as two framed doors instead of a black slab; rock pillars in stone tone. Unsure-match cap remains; no identity evidence fabricated.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity remains unproven: assumptive nearest footprint 7.9 m from the NRHP point with no point-in confirmation, so unsure-match caps the verdict; the rear elevation is a blank shiplap wall.
footprintProblem: unsure-match

Fix verified: sunporch, front gables and west shed/bay in wall material instead of blank cream, sunporch lights reduced to framed sash, basement garage as two framed doors, rock pillars in stone tone. Lateral bungalow massing with low side gables, outset sunporch, entry porch over the garage and two chimneys follows the evidence with no regression.
