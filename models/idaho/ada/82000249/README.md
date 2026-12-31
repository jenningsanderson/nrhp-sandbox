---
nrhp_ref: '82000249'
name: Tourtellotte, John, Building
state: idaho
county: ada
city: Boise
address: 210-222 N. 10th St.
gers_id: b4f25cb5-e14d-4b73-ba4e-e73051440877
overture_version: 1
status: finished
held_reason: null
lon: -116.204409075
lat: 43.618022625
eave_height_m: 5.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000249
sculpt: sculpt.py
anchor:
  lon: -116.204409075
  lat: 43.618022625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004a5d328e110d5dc01a7d16951ecf45408b71fe26140d5dc0e962d34a21cf4540dc018d88180d5dc0773c1c1318cf4540bf5076e9150d5dc0d1031f8315cf45404a5d328e110d5dc01a7d16951ecf4540
  bbox:
  - -116.2046224
  - 43.617844
  - -116.2041965
  - 43.6182035
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 82000249 — Tourtellotte, John, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

one-story stuccoed reinforced concrete commercial building filling 50-by-122ft southeast corner lot at Tenth and Bannock, long low flat-roofed block, cast panels resembling stone blocks, continuous frieze of swags and discs, blocky pilasters dividing bays three on Bannock and eight on Tenth, shop fronts plate glass below and deep multi-light mezzanine lights above. Photo view from north-northwest, detail from west-northwest.

## Match decision

Chosen b4f25cb5 dist3.3 area587m2 37.8x15.7m matches documented 37.2x15.2m; point-in 896ed067 area2856m2 is merged downtown block rejected as wrong-building/merged, Banner Bank e6ee456d rejected. Hence none for chosen footprint. Extant in 2018 photo.
Anchor = footprint ring vertex-mean (-116.204409075, 43.618022625), never the NRHP point
(-116.20418681199999, 43.61807826000006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.3 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.6 m / total 6.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.78, 0.74, 0.66, 1], roof [0.48, 0.46, 0.44, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Swag frieze as plain band; signage not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000249 Tourtellotte, John, Building (stage-3)
Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Swag/disc frieze and multi-light mezzanine glazing are reduced to plain bands and single dark shopfront slabs; rear walls blank.
footprintProblem: none
Evidence: NPS/photo: one-story stuccoed concrete 50x122 ft corner block, cast stone-like panels, swag frieze, pilasters 3 bays Bannock/8 Tenth, plate glass below deep multi-light mezzanine above. Render: long flat-roof mass, 8+3 shopfront bays in two tiers, pilaster piers and ashlar texture (mean 0.77/0.72/0.65) apt; chosen footprint matches documented size. Candidate==stage-3.
