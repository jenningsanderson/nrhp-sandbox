---
nrhp_ref: '81000246'
name: Howard County Courthouse
state: iowa
county: Howard
city: Cresco
address: Elm St.
gers_id: ee3e1eb4-ad62-4993-84f3-67119882fc81
status: held
held_reason: "Independent re-judge stage 5 below bar: tiered cupola added but clock/pavilions barely read, hip roof and blank 1964 additions dominate, sash panes render as bowtie shards; reassigned named footprint fits"
footprint_problem: none
lon: -92.11569575
lat: 43.37349173
eave_height_m: 9.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000246
  nomination_digitized: digitized (judge fetched paced 2026-12-31; sculptor had pdfhost 503)
quality:
  verdict: HELD
  mean_score: 3.00
  scores: {massing_roof: 3, openings_bays: 2, features: 3, materials_color: 3, footprint_fit: 4}
  footprint_problem: none
  held_reason: "Independent re-judge stage 5 below bar: tiered cupola added but clock/pavilions barely read, hip roof and blank 1964 additions dominate, sash panes render as bowtie shards; reassigned named footprint fits"
  review_status: "independent re-judge stage 5 2026-12-31 (Iowa W2-9, not sculptor); see JUDGE.md"
  evidence_gap: "Photo-reviewed: NPS Text+Photos digitized and viewed by judge (front elevation); rear/side additions undocumented in viewed photo."
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.11569575
  lat: 43.37349173
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000130000009604a8a9650757c0b1ab240dc9af4540267d10b8640757c054d27943d0af454002d2a34e650757c0663d6b6dd0af454008a98020650757c0958dbdcdd1af454037f9d280660757c0065d0c2fd2af4540fb0e3455660757c06a36ea7cd3af4540c53a55be670757c02e0494e1d3af454018acdd1b680757c000e88b18d1af45409ba10271680757c048dc0830d1af4540308feb95680757c019e8da17d0af4540d6e7c5e4680757c0365daa2dd0af4540a6d65647690757c0b514353dcdaf4540300219f0680757c0d960e124cdaf4540a7913b11690757c0445f8b27ccaf45402aa105b2680757c03e2c8a0dccaf454035351a0a690757c0cf7c186bc9af454095cdc1d8670757c016e75e16c9af4540cb564dc6670757c0c3a04ca3c9af45409604a8a9650757c0b1ab240dc9af4540
  bbox: [-92.1158007, 43.3733231, -92.1155224, 43.3736536]
publishable: false
---

# 81000246 - Howard County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with evidence.
No generic generator, no photo textures. County index not edited by the
sculptor; coordinator folds status/GERS reassignment in. Status: **held** (independent re-judge stage 5, mean 3.00, HELD; see below).

## Evidence

1879-80 Italianate, red/buff brick, two 1964 additions (nomination/inventory via NPS search index; NPS pdfhost 503 on 2026-12-31 after paced fetch, no 429). Wikimedia photo viewed: 2-storey main block, pedimented west pavilion, arched buff-trim windows, white clock cupola, 1-storey front additions.

## Match decision

Index match 679d6736 (331 m2, 1.4 m from NRHP point) rejected as wrong building. Chosen ee3e1eb4 named "Howard County Courthouse" (571 m2, civic, OSM+ML, h10.3) despite ~160 m from displaced NRHP point; name/size/civic class converge. footprintProblem: none. Anchor is the footprint ring vertex-mean
(-92.11569575, 43.37349173), embedded in
`sculpt.py` as FOOTPRINTS + WKB. Geometry from
`hidden_files/iowa-2026-12-31/overture-iowa-w123.json`.

## Stages

1 massing: main block + west pavilion + N/S 1964 additions + cupola. 2 openings: arched sash, entrance, clock disc, addition panels. 3 materials: red brick/buff trim bands, sign band, corner piers, steps; wall baseColorFactor written.

## Independent judge (2026-12-31, Iowa W2-9)

Mean 3.00 (massing 3, openings 3, features 2, materials 3, footprint 4), verdict **HELD**, status `held`, footprintProblem `none`. Full review in `JUDGE.md`. Photo-reviewed: NPS Text+Photos digitized and viewed by judge (front elevation); rear/side additions undocumented in viewed photo.

## Stage-5 fix (2026-12-31, held pending re-judge)

Tiered cupola rebuilt (clock tier with disc faces on 4 sides, cornice, belfry tier with regular openings, pyramid cap/finial); gabled end pavilions added on west front with pediment oculi (cached NPS photo viewed); 1964 additions lowered; all sash regularised to rect; sculpt centre corrected. Candidate = stage 5. Wall `baseColorFactor` written (wall_color_from_stage=3); extras stage 5 / held-pending-re-judge; `rounds/stage-5.gltf` = `candidate.gltf`; `render.png` re-rendered. Prior judge scores/verdict above unchanged until independent re-judge.

## Independent re-judge — stage 5 (2026-12-31, Iowa W2-9)

Mean 3.00 (massing 3, openings 2, features 3, materials 3, footprint 4), verdict **HELD**, status `held`, footprintProblem `none`, publishable false. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 — not met. Full review in `JUDGE.md`. No sculpt edits by judge; county index not edited by judge (coordinator folds status/quality/footprint in).
