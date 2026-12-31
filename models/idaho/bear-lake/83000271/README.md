---
nrhp_ref: '83000271'
name: Preston Bungalow
state: idaho
county: bear-lake
city: Paris
address: W. Center St.
gers_id: 0ab4865d-ae3c-4b5b-a2bc-af3a14d67efe
overture_version: 2
status: finished
held_reason: null
lon: -111.40227100000001
lat: 42.2272615
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000271
sculpt: sculpt.py
anchor:
  lon: -111.40227100000001
  lat: 42.2272615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c38366d7bdd95bc04968cbb9141d4540c38366d7bdd95bc088bb7a15191d4540c80c54c6bfd95bc088bb7a15191d4540c80c54c6bfd95bc04968cbb9141d4540c38366d7bdd95bc04968cbb9141d4540
  bbox:
  - -111.40233
  - 42.227195
  - -111.402212
  - 42.227328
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

# 83000271 — Preston Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"porchless clapboarded cottage, hip-roofed with a short ridge running front to back"; hip-and-ridge dormer three square windows front slope, exposed rafters, front door slightly left of center, tripled sash either side, shed rear addition, hip-and-ridge west addition with slat panels. Photo view from south.

## Match decision

Point-in chosen 9.7x14.7m area143.0m2 score90 dist0. Neighbours 11.2m/17.7m rejected.
Anchor = footprint ring vertex-mean (-111.40227100000001, 42.2272615), never the NRHP point
(-111.40227965899999, 42.22729272000004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.2 m / total 6.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: West slat panels as trim band.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Tripled front sash merged into one oversized pane; side additions nearly blank
footprintProblem: none
Porchless hip-roofed cottage with short front-to-back ridge, three-window hip dormer on the front slope, door left of centre and rear/west additions matches text and photo. Point-in 9.7x14.7m outline is consistent.
