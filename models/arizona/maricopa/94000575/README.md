---
nrhp_ref: '94000575'
name: Suhwaro Hotel
state: arizona
county: maricopa
city: Chandler
address: 58 W. Buffalo St.
gers_id: c01d3b93-0fc5-43b2-9dce-a888d1e5ff88
overture_version: 2
status: finished
held_reason: null
lon: -111.84232374
lat: 33.30482886
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000575
sculpt: sculpt.py
anchor:
  lon: -111.84232374
  lat: 33.30482886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a50b692e7f55bc0f3c1d77c01a740408434be8ae7f55bc07859b85109a740404dfe8238eaf55bc0b415455909a74040531a7b40eaf55bc02f7e648401a740408a50b692e7f55bc0f3c1d77c01a74040
  bbox:
  - -111.8424226
  - 33.3047329
  - -111.8422572
  - 33.3049728
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 94000575 — Suhwaro Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1916 Mission Revival Suhwaro/Saguaro Hotel, 2-story brick ~50x82ft, 15ft first + 8.5ft second ceilings, 2ft parapet, flat composition roof, south Buffalo St facade plate-glass store windows, 4 large segmental-arch upper openings (infilled in photo), 15x40ft front awning on columns, two clerestory monitor skylights, Mission stepped parapet. Photo 1 viewed.

## Match decision

Chosen GERS `c01d3b93-0fc5-43b2-9dce-a888d1e5ff88` v2, score 90.0, dist 0.0 m,
area 401.9 m². point-in-footprint, footprint 15.4x26.5m matches documented 15.2x25.0m; main inset north so awning stays inside footprint bbox.
Anchor = footprint ring vertex-mean (-111.84232374, 33.30482886), never the NRHP point
(-111.84229331699999, 33.30492390300003). Mapillary not used — NPS text/photos
sufficient for form; identity uncertainty, where flagged, is recorded above.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on Phoenix-grid axes (u=east, v=north),
   roof forms per nomination; merged/oversize footprints shrunk to documented
   dimensions toward the NRHP point, bbox inside footprint.
2. Openings: flat dark strip-panels (sub-panels ≤1.1 m) proud of modelled wall
   planes with pale trim backing, dense regular rhythm on primary and secondary
   elevations; infilled openings as pale panels; no door/window overlap.
3. Refinement: bands/cornices, documented porches/porticos as open colonnades,
   towers/dormers/chimneys/signage only where documented (blank pale sign
   panels, no lettering).

Palette WALL [0.86, 0.83, 0.76, 1] / ROOF [0.72, 0.7, 0.66, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
8.6 m / total 9.4 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity confident; unseen elevations follow the
documented rhythm.

## Judge reviews

Awaiting independent judge.
