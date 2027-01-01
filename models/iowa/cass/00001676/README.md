---
nrhp_ref: '00001676'
name: Nishnabotna Ferry House
state: iowa
county: Cass
city: Lewis
address: W. Minnesota St.
gers_id: baf23b6e-7bbb-4152-98f6-fdde2e05290f
status: finished
held_reason: null
footprint_problem: none
lon: -95.09389580
lat: 41.30836305
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001676.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001676.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001676
  nomination_digitized: true
quality:
  verdict: PASS
  score: 3.70
  mean: 3.70
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-11; agent a221a970-7d5a-4421-9398-63227a83cdb4"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.09389580
  lat: 41.30836305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000002ebd474703c657c08655bc9179a7444087d79a5203c657c07b6bbb6477a744407c60c77f01c657c0f3b5c24f77a744402346747401c657c0fd9fc37c79a744402ebd474703c657c08655bc9179a74440
  bbox: [-95.0939528, 41.3083286, -95.0938388, 41.3083975]
publishable: true
---

# 00001676 - Nishnabotna Ferry House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence photographs. No generic generator (sculpt_lib primitives only),
no photo textures. County index not edited by the sculptor; coordinator
folds status/GERS corrections in.

## Evidence and match

Section 7 read: c.1857 Greek Revival 24x26 ft 1.5-story wood house, horizontal drop siding, plain milled surrounds/corner boards/fascia, sandstone foundation, corrugated metal roof over wood shingles, small dormer on west side (may be later), south door arched top, twelve-pane double-hung window north upstairs, entry stoop south now gone. Photos viewed (mostly interiors; exteriors show weathered siding, steep gable, dormer). Named Overture candidate 'Ferry House / Mormon Crossing' 68.8 m2 matches 24x26 ft plan.

Footprint: Overture 2026-12-16.0 GERS `baf23b6e-7bbb-4152-98f6-fdde2e05290f` v1,
68.8 m2. Anchor is the footprint ring vertex-mean
(-95.09389580, 41.30836305), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination Text/Photos PDFs fetched cache-first (paced, no 429)
and read/viewed, except as noted above.

## Status

**Held pending independent judge.** No judge scores are claimed; an
independent judge should score massing/roof, openings/bays, features,
materials/color and footprint fit (footprint_problem: none) against
the nomination text/photos before any publishable verdict.
