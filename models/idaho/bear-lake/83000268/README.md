---
nrhp_ref: '83000268'
name: Lewis, Fred, Cottage
state: idaho
county: bear-lake
city: Paris
address: W. 2nd, North
gers_id: fe11418d-ddac-4dd0-b988-eac9dc638690
overture_version: 2
status: finished
held_reason: null
lon: -111.406323
lat: 42.23144575
eave_height_m: 3.1
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000268
sculpt: sculpt.py
anchor:
  lon: -111.406323
  lat: 42.23144575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065df15c1ffd95bc09c525e2ba11d45407cb94f8e02da5bc024eeb1f4a11d4540ed2c7aa702da5bc07fa1478c9e1d454006d7dcd1ffd95bc06d3656629e1d454065df15c1ffd95bc09c525e2ba11d4540
  bbox:
  - -111.406412
  - 42.231396
  - -111.406235
  - 42.231505
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000268 — Lewis, Fred, Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"low-profiled, shiplap-sided cottage of the small classical box type: approximately square plan, hipped roof (here fully pyramidal, with no ridgebeam), and symmetrical facade" centered entry window either side; gabled outset porch squared battered Greek Doric columns, vertical-siding gable with angled half-timber slats, exposed rafters, three west windows one east, one corbelled brick chimney. Photo view from northeast.

## Match decision

Nearest candidate 8.1m, rotated rectangle 14.3x~10.5m area148.8m2 west of Lewis Bungalow candidate, matching point ordering; model inset in rotated frame. Lewis candidate 18.2m east rejected.
Anchor = footprint ring vertex-mean (-111.406323, 42.23144575), never the NRHP point
(-111.40624531899999, 42.23155666300005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -8 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.1 m / total 6.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Half-timber slats simplified to vertical/angled trim strips.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Porch gable underscaled; half-timber slats simplified
footprintProblem: none
Facade shows fully pyramidal hip, centred entry with window either side and gabled outset porch on squared columns, matching the classical-box description and photo. Trapezoid footprint is oversized/rotated, but the square house is inset and point ordering west of Lewis Bungalow supports identity; not cap-level wrong shape.
