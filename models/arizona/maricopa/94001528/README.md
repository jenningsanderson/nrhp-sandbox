---
nrhp_ref: '94001528'
name: Cisney, George E., House
state: arizona
county: maricopa
city: Phoenix
address: 916 E. McKinley St.
gers_id: 8d4290a9-c61a-459c-95c5-7b9ff1d25bcc
overture_version: 2
status: finished
held_reason: null
lon: -112.0613415
lat: 33.456972
eave_height_m: 4.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001528
sculpt: sculpt.py
anchor:
  lon: -112.0613415
  lat: 33.456972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000098a3c7efed035cc08b96f2107cba40409fc893a4eb035cc08b96f2107cba40409fc893a4eb035cc0411a040c81ba404098a3c7efed035cc0411a040c81ba404098a3c7efed035cc08b96f2107cba4040
  bbox:
  - -112.0613975
  - 33.4569112
  - -112.0612575
  - 33.4570632
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 94001528 — Cisney, George E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1897 George E. Cisney House, square 1.5-story brick sheathed stucco 40x50ft, steep hip asphalt roof multiple hipped dormers, stone foundation, deep veranda front+west masonry piers, wood double-hung windows, leaded-glass top lites principal facades, central glazed door sidelights/transom, facade dormer door to balcony over veranda. Photo 1 viewed.

## Match decision

Chosen GERS `8d4290a9-c61a-459c-95c5-7b9ff1d25bcc` v2, score 36.2, dist 3.8 m,
area 218.5 m². score36.2 dist3.8, footprint 13.0x16.8m vs documented 12.2x15.2m + verandas.
Anchor = footprint ring vertex-mean (-112.0613415, 33.456972), never the NRHP point
(-112.06143878399996, 33.45693267300004). Mapillary not used — NPS text/photos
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

Palette WALL [0.86, 0.82, 0.73, 1] / ROOF [0.4, 0.38, 0.36, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
4.6 m / total 8.8 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity confident; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Hipped dormers raised to 5.0 m base and pushed outward to the eave line so they read in the steep hip roof, leaded-glass top-lite bands added over principal south/west windows, entry sidelights and masonry veranda corner piers added. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
