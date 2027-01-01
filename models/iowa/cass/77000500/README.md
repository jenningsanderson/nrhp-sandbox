---
nrhp_ref: '77000500'
name: Hitchcock, Rev. George B., House
state: iowa
county: Cass
city: Lewis
address: 63788 567th Lane
gers_id: ccba24c1-abdf-4654-af79-15c4c20db345
status: finished
held_reason: null
footprint_problem: none
lon: -95.10350250
lat: 41.30325265
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000500
  nomination_digitized: true
quality:
  verdict: PASS
  score: 3.80
  mean: 3.80
  scores: {massing_roof: 4.0, openings_bays: 4.0, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-11; agent a221a970-7d5a-4421-9398-63227a83cdb4"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.10350250
  lat: 41.30325265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000002670eb6e9ec657c0fa804067d2a6444084f9861da1c657c0883b2872d2a64440cbd6fa22a1c657c0e9abf58fcfa644406d4d5f749ec657c05af10d85cfa644402670eb6e9ec657c0fa804067d2a64440
  bbox: [-95.103585, 41.303208, -95.10342, 41.3032973]
publishable: true
---

# 77000500 - Hitchcock, Rev. George B., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence photographs. No generic generator (sculpt_lib primitives only),
no photo textures. County index not edited by the sculptor; coordinator
folds status/GERS corrections in.

## Evidence and match

Section 7 read: 1856 two-story rectangular locally-quarried reddish-brown sandstone, random ashlar rough-dressed blocks, limestone rubble foundation, vernacular Federal; front (south) symmetrical three-bay, central entry flanked by single windows first floor, three across second; rear (north) central door closely flanked by two windows first, one second left of center; east/west two symmetrically placed windows each floor, basement entry just off-center east cut into slope with concrete/sandstone sidewalls and double doors; 2/2 double-hung windows, front door sidelights + five-pane transom, cantilevered porch hood early-20th-c., dressed sandstone lintels/sills, hip roof wood shingles. Photos viewed (south/east stone elevations, hood). Named candidate 'Hitchcock House' 134 m2 fits plan.

Footprint: Overture 2026-12-16.0 GERS `ccba24c1-abdf-4654-af79-15c4c20db345` v2,
134.0 m2. Anchor is the footprint ring vertex-mean
(-95.10350250, 41.30325265), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination Text/Photos PDFs fetched cache-first (paced, no 429)
and read/viewed, except as noted above.

## Status

**Held pending independent judge.** No judge scores are claimed; an
independent judge should score massing/roof, openings/bays, features,
materials/color and footprint fit (footprint_problem: none) against
the nomination text/photos before any publishable verdict.
