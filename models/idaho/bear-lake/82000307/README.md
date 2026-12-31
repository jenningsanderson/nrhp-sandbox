---
nrhp_ref: '82000307'
name: Thomas Sleight Cabin
state: idaho
county: bear-lake
city: Paris
address: Main St.
gers_id: 645aa54e-39f1-43e6-8f35-cfd51b851215
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4016435
lat: 42.223848000000004
eave_height_m: 2.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000307
sculpt: sculpt.py
anchor:
  lon: -111.4016435
  lat: 42.223848000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000325871aab5d95bc003eb387ea81c4540325871aab5d95bc0645b069ca51c4540213b6f63b3d95bc0645b069ca51c4540213b6f63b3d95bc003eb387ea81c4540325871aab5d95bc003eb387ea81c4540
  bbox:
  - -111.401713
  - 42.223804
  - -111.401574
  - 42.223892
publishable: false
footprint_problem: too-big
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

# 82000307 — Thomas Sleight Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

'About sixteen feet square' log cabin, gable-end facade, centered panel door east wall, single window south wall pegged into log wall; shingled gable roof on log purlins about forty-five degrees; log sill foundation, round logs V-notched, interstices split lumber/poles, logs extend beyond joint. Photo from southwest.

## Match decision

Point-in 645aa54e v2 score90 dist0 area112m2 bbox11.5x9.7, far larger than documented 4.9m square; cabin modelled at documented size inset, remainder low plinth. Adjacent candidates are neighbouring houses, rejected.
Candidate 645aa54e-39f1-43e6-8f35-cfd51b851215 v2 score 90.0 dist 0.0m area 111.5m2.
Anchor = footprint ring vertex-mean (-111.4016435, 42.223848000000004), never the NRHP point
(-111.40159124299998, 42.22382774600004).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 2.6 m / total 5.1 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.35, 0.27, 0.2, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Log coursing represented by dark wall texture/corner posts, not individual logs.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: 111 m2 outline vs documented 16 ft square cabin; cream plinth slab dwarfs the 5x5 m model in plan
footprintProblem: too-big

Cabin itself is well proportioned: about 5 m square, eave 2.6 m, ridge 5.1 m at roughly 45 degrees, centred east panel door and single south window, dark log-coloured walls. Log coursing/notching is only texture, gable UV pattern is herringbone-like, and door glazing grid is invented. Footprint is more than four times documented area with slab-dominating plinth. Footprint cap applies.

Fix round (stage-5, candidate byte-identical, no stage-4): quiet earth-tone 0.35 m plinth (cap remains, outline >4x documented cabin); plain panel door (invented glazing grid removed). Scores/verdict unchanged pending re-judge.

Final scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: 111 m2 outline vs documented 16 ft square cabin; plinth dwarfs 5x5 m model in plan
footprintProblem: too-big
Quiet earth plinth and plain panel door (invented glazing removed) verified. Cabin proportion, steep gable, centred east door and single south window match evidence; log coursing is texture only with herringbone gable UVs. Footprint cap applies.
