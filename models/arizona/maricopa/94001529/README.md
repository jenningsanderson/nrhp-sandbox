---
nrhp_ref: '94001529'
name: Coe, H. M., House
state: arizona
county: maricopa
city: Phoenix
address: 365 N. 4th Ave.
gers_id: 8eba5a19-3e5c-497f-918f-8eb4c969f9b7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07868011
lat: 33.45372661
eave_height_m: 3.9
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001529
sculpt: sculpt.py
anchor:
  lon: -112.07868011
  lat: 33.45372661
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000006c0487bc0a055cc0df196d5512ba40405b74571b08055cc014d10a6712ba40401ab3db1d08055cc06711e56613ba40404f255ef907055cc0fcd0bb6713ba4040430477fb07055cc06725523f14ba4040d2904ce207055cc0fce4284014ba404091cfd0e407055cc0bf982d5915ba4040dd60a8c30a055cc06062e24515ba40401e2224c10a055cc03773a32314ba40406c0487bc0a055cc0df196d5512ba4040
  bbox:
  - -112.078782
  - 33.4536845
  - -112.0786062
  - 33.4537765
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001529 — Coe, H. M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1895 H.M. Coe House, L-shaped 1-story brick 25x35ft, hipped roof intersected by front gable over offset ell + hipped dormer, standing-seam metal roof, stone foundation, faces west, recessed entry veranda turned posts, segmental-arch 3/1+1/1 windows, off-centre entry side of ell, scalloped/diamond shingles + semi-circular multi-lite gable window, rear addition in footprint. Photo 1 viewed.

## Match decision

Chosen GERS `8eba5a19-3e5c-497f-918f-8eb4c969f9b7` v2, score 33.5, dist 6.5 m,
area 155.2 m². nearest 6.5m score33.5 east of point consistent west-facing; identity_held assumptive (<34); note same GERS was 3rd candidate for removed Campbell 361 next door - Coe 365 is the extant match.
Anchor = footprint ring vertex-mean (-112.07868011, 33.45372661), never the NRHP point
(-112.07872140699999, 33.45362677400004). Mapillary not used — NPS text/photos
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

Palette WALL [0.56, 0.34, 0.26, 1] / ROOF [0.55, 0.57, 0.58, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
3.9 m / total 6.8 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held assumptive; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Brick via wall factor, ell gable ridge raised and main hip lowered/inset increased to clean the roof junction, windows changed to segmental-arch panels, shingle-course strips on the front gable. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
