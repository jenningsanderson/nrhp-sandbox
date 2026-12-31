---
nrhp_ref: '93000743'
name: Garfield Methodist Church
state: arizona
county: maricopa
city: Phoenix
address: 1302 E. Roosevelt St.
gers_id: b5686543-2e41-4bd2-b1ce-90080357dec0
overture_version: 3
status: finished
held_reason: null
lon: -112.05395474
lat: 33.45914993
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000743
sculpt: sculpt.py
anchor:
  lon: -112.05395474
  lat: 33.45914993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006c6bfaa273035cc0412ac58ec6ba4040115c40c376035cc0e2218c9fc6ba4040e1d7a3cb76035cc0bae2981bc2ba40403d7a68c471035cc020f0c000c2ba4040d83e2ebb71035cc04deceb0ac7ba40400c4cb8a173035cc047e7fc14c7ba40406c6bfaa273035cc0412ac58ec6ba4040
  bbox:
  - -112.0541257
  - 33.4590455
  - -112.0538166
  - 33.4592005
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000743 — Garfield Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926 Mission Revival wire-cut brick, 80x40ft, 2-story, gable asphalt roof (tile at ridges only), faces west, corner entry vestibule simulating bell tower with curvilinear parapet + round-arch bell opening, huge round-arch focal window and tall sanctuary arches infilled plaster, circle-head casements over elliptical-arch doorways. Photo 1 viewed.

## Match decision

Chosen GERS `b5686543-2e41-4bd2-b1ce-90080357dec0` v3, score 90.0, dist 0.0 m,
area 453.3 m². point-in-footprint; nave at documented 24.2x12.2m, east low range = later addition inside footprint.
Anchor = footprint ring vertex-mean (-112.05395474, 33.45914993), never the NRHP point
(-112.05382616799994, 33.459162228000025). Mapillary not used — NPS text/photos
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

Palette WALL [0.48, 0.28, 0.22, 1] / ROOF [0.35, 0.33, 0.32, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
6.4 m / total 9.6 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity confident, east addition undocumented in nomination; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Wire-cut brick now carried by wall baseColorFactor (pale-texture tint), stepped parapet boxes replaced by 7-segment bell-curve Mission parapet on the corner tower west face, undocumented east addition shortened (v to 2.0) and lowered to 3.6 m so the documented 24.2x12.2 m nave dominates, tile ridge strip added. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
