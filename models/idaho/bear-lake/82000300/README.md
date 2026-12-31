---
nrhp_ref: '82000300'
name: Rogers, Frederick, House
state: idaho
county: bear-lake
city: Paris
address: W. 2nd, North
gers_id: edcbc3a8-0d5a-4616-8eb6-f985e5e8b752
overture_version: 2
status: finished
held_reason: null
lon: -111.407885
lat: 42.2308815
eave_height_m: 5.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000300
sculpt: sculpt.py
anchor:
  lon: -111.407885
  lat: 42.2308815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000172eabb019da5bc01079cbd58f1d45409e95b4e21bda5bc01079cbd58f1d45409e95b4e21bda5bc04e4700378b1d4540172eabb019da5bc04e4700378b1d4540172eabb019da5bc01079cbd58f1d4540
  bbox:
  - -111.407952
  - 42.230811
  - -111.407818
  - 42.230952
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

# 82000300 — Rogers, Frederick, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Frederick Rogers house 1890s W 2nd North Queen Anne 1.5-story: steeply-pitched truncated-hip core, deep gabled ell left front shallow clipped ell left side, hip porch centred entry triple window squared battered Doric columns, one-story polygonal bay on large ell, shiplap first story/gables shaped shingles upper half-story diagonal board band, curvilinear brackets molded heads, round-headed upper windows gabled wall dormers paired right single centre, two corbelled chimneys. Photo front.

## Match decision

Chosen edcbc3a8 v2 score39.9 dist0.1m area172m2 11.0x15.7m; rotated similar 952dfb53 at 14.4m rejected as neighbour.
Anchor = footprint ring vertex-mean (-111.407885, 42.2308815), never the NRHP point
(-111.40781668399995, 42.23092064200006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.0 m / total 7.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.44, 0.4, 0.36, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Side ell compressed; dormer positions from text/photo.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000300

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: The polygonal bay on the large ell renders as two oversized black slabs and the shaped-shingle upper half-story is plain cream.
footprintProblem: none

Queen Anne massing reads against the photo: steeply-pitched truncated-hip core, deep gabled ell at left front, hip porch sheltering centred entry and triple window, gabled wall dormers with round-headed paired/single windows, shiplap first story with two-tone shingle zone and diagonal band above, and two corbelled chimneys. Footprint 0.1 m from the NRHP point with the rotated neighbour clearly farther; plan fills the outline.
