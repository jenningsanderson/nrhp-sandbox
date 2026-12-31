---
nrhp_ref: '98001171'
name: Georgetown Relief Society Hall
state: idaho
county: bear-lake
city: Georgetown
address: 161 3rd NW St.
gers_id: 7fcecabc-9075-4074-87a5-52863fff0c91
overture_version: 4
status: finished
held_reason: null
lon: -111.37055050000001
lat: 42.474013
eave_height_m: 3.2
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001171
sculpt: sculpt.py
anchor:
  lon: -111.37055050000001
  lat: 42.474013
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f6251b0fb6d75bc0b4e55c8aab3c4540c0b0fcf9b6d75bc0718e3a3aae3c4540255cc823b8d75bc048fb1f60ad3c45405bd1e638b7d75bc08b5242b0aa3c4540f6251b0fb6d75bc0b4e55c8aab3c4540
  bbox:
  - -111.370614
  - 42.473959
  - -111.370487
  - 42.474067
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 98001171 — Georgetown Relief Society Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-story single cell timber frame on log sills/rubble stones, drop siding, gable-front roof metal panels, flat corner/cornice/verge boards; front (north) single central four-panel door pedimented architrave; side elevations identical three bays each two-over-two sash; rear (south) no openings." Address 161 3rd NW; photo gable front + 3-bay side.

## Match decision

Nearest candidate 22.6m, rotated rectangle 10.2x6.5m area66.1m2 matching single-cell hall; next 33.9m larger 174.3m2 rejected. Offset point hence unsure-match; model in rotated outline frame, front at -u (northwest).
Anchor = footprint ring vertex-mean (-111.37055050000001, 42.474013), never the NRHP point
(-111.37022004699998, 42.474034096000025).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -63 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.2 m / total 5.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.55, 0.56, 0.55, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Pedimented architrave as trim lintel.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Pedimented door architrave reduced to a trim lintel
footprintProblem: none
Identity judged established despite the 22.6m point offset: the 10.2x6.5m rotated rectangle matches the single-cell hall's proportions (next candidate far larger), and renders show gable-front metal roof, central front door and identical three-bay sides with drop siding.
