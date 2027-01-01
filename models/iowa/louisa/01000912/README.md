---
nrhp_ref: '01000912'
name: Commercial Hotel
state: iowa
county: Louisa
city: Wapello
address: 227 N. Main St.
gers_id: 4cbc4528-dfb3-42d0-a272-a23973107f26
status: held
held_reason: "Independent re-judge stage 5 below bar: 2-storey porch and asphalt roof added, but joined school/hotel still one hip block (1853 gable-front school and L-junction lost), sash shards"
footprint_problem: none
lon: -91.186908
lat: 41.181001
eave_height_m: 7.2
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000912.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000912.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000912
  nomination_digitized: digitized (judge fetched paced 2026-12-31)
quality:
  verdict: HELD
  mean_score: 2.80
  scores: {massing_roof: 3, openings_bays: 2, features: 3, materials_color: 3, footprint_fit: 3}
  footprint_problem: none
  held_reason: "Independent re-judge stage 5 below bar: 2-storey porch and asphalt roof added, but joined school/hotel still one hip block (1853 gable-front school and L-junction lost), sash shards"
  review_status: "independent re-judge stage 5 2026-12-31 (Iowa W2-9, not sculptor); see JUDGE.md"
  evidence_gap: "Photo-reviewed: NPS Text+Photos digitized/viewed (front elevations). Rear undocumented."
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.186908
  lat: 41.181001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000007cb60e0ef6cb56c0c45be7df2e974440bc57ad4cf8cb56c0f513ce6e2d974440b1f7e28bf6cb56c0512ff834279744407156444df4cb56c0217711a6289744407cb60e0ef6cb56c0c45be7df2e974440
  bbox: [-91.18703, 41.180884, -91.186786, 41.181118]
publishable: false
---

# 01000912 - Commercial Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with evidence.
No generic generator, no photo textures. County index not edited by the
sculptor; coordinator folds status/GERS reassignment in. Status: **held** (independent re-judge stage 5, mean 2.80, HELD; see below).

## Evidence

Two joined 2-storey brick parts: 1853 school and 1906 L-shaped brick-veneer hotel wing (H. O. Pease), hip roof, present 2-storey porch late-1930s (nomination via NPS search index; pdfhost 503). Wikimedia photo viewed: white painted brick, green trim, dentil band, paired sash, tall porch column.

## Match decision

Index match 4cbc4528 kept (point-in-footprint, 286 m2, 12.8x22.3 m). footprintProblem: none; internal junction of the two parts not in outline. Anchor is the footprint ring vertex-mean
(-91.186908, 41.181001), embedded in
`sculpt.py` as FOOTPRINTS + WKB. Geometry from
`hidden_files/iowa-2026-12-31/overture-iowa-w123.json`.

## Stages

1 massing: 2-storey block, hip roof, 2-storey porch, chimney. 2 openings: paired front sash, door, side/rear sash. 3 materials: white brick/green dentils and trim, porch rails, steps; wall baseColorFactor written.

## Independent judge (2026-12-31, Iowa W2-9)

Mean 2.40 (massing 3, openings 2, features 2, materials 2, footprint 3), verdict **HELD**, status `held`, footprintProblem `none`. Full review in `JUDGE.md`. Photo-reviewed: NPS Text+Photos digitized/viewed (front elevations). Rear undocumented.

## Stage-5 fix (2026-12-31, held pending re-judge)

Full-width 2-storey porch across hotel front (6 tall columns, rails both levels), school/hotel L-junction pier at v=0.5, roof changed dark-green→asphalt grey and lowered, paired sash regularised (cached NPS photo viewed). Candidate = stage 5. Wall `baseColorFactor` written (wall_color_from_stage=3); extras stage 5 / held-pending-re-judge; `rounds/stage-5.gltf` = `candidate.gltf`; `render.png` re-rendered. Prior judge scores/verdict above unchanged until independent re-judge.

## Independent re-judge — stage 5 (2026-12-31, Iowa W2-9)

Mean 2.80 (massing 3, openings 2, features 3, materials 3, footprint 3), verdict **HELD**, status `held`, footprintProblem `none`, publishable false. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 — not met. Full review in `JUDGE.md`. No sculpt edits by judge; county index not edited by judge (coordinator folds status/quality/footprint in).
