---
nrhp_ref: '94000896'
nrhp_refs_all:
- '94000896'
name: Kalispell Flour Mill
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 506 W. Center St.
gers_id: 4c1a625f-2424-41f1-aca9-0279873ed62e
status: finished
publishable: true
held_reason: null
lon: -114.32207175135136
lat: 48.197549175675675
eave_height_m: 16.0
total_height_m: 27.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000896
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR/COMPLEX: matched footprint (18.4x23.6m wavy merged outline) is only the six-tank
    cluster; contributing one-story brick office/warehouses/mill west of tanks are outside footprint and
    NOT modelled. Tank array 2x3 at text diameter/height sits inside footprint with margin; footprint
    likely includes apron/modern connections. Overture height 16m rejected vs text 85ft.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000896.py
model_file: models/montana/flathead/models-by-gers/4c1a625f-2424-41f1-aca9-0279873ed62e.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32207175135136
  lat: 48.197549175675675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000025000000684b0cb89d945cc0df0c480c4c19484074df20109e945cc068942efd4b194840ea0f83af9e945cc021729fc14b1948400ee665039f945cc051e2cee04a194840e438a6dd9e945cc0da835a1d4a1948402642d94a9e945cc02ef87eb44919484091de26929e945cc0937b702d49194840615a8a9a9e945cc0b1dcd26a48194840f6bd3c539e945cc0521c51eb4719484091f8cbdd9d945cc0763aebae4719484056c675429e945cc0177a692f47194840cd107d2d9e945cc0be62b25d4619484062742fe69d945cc024e6a3d64519484074f9c55b9d945cc0dcc3149b451948403fb8f1dd9c945cc09b5ebde545194840eb5d72929c945cc01e3dd928461948408698011d9c945cc03b84961a4619484010689f7d9b945cc059f965304619484004d48a259b945cc023ccfe8a4619484022ed35f39a945cc0dcbddc274719484063dcc3149b945cc0a0e7aad447194840e6badf579b945cc0d5fa6c2e48194840aa8889bc9b945cc0882f1345481948409ff474649b945cc0ab3308bd481948405d05e7429b945cc0816ca34b49194840e6badf579b945cc057a53eda4919484051572d9f9b945cc07ba933524a194840ce5e6c109c945cc0a456f3774a1948400a91c2ab9b945cc051e2cee04a1948406999fb9a9b945cc074e6c3584b194840c2ca57b89b945cc086dbebee4b194840a4b1acea9b945cc0f7aa3a504c1948402790c82d9c945cc0b545e39a4c194840a497079f9c945cc07a8956934c19484080a77fff9c945cc0bbeead484c19484074f9c55b9d945cc05685611b4c194840684b0cb89d945cc0df0c480c4c194840
  bbox:
  - -114.3222054
  - 48.1974367
  - -114.3219574
  - 48.1976503
  index_anchor_offset_m: 1.28
---

# 94000896 — Kalispell Flour Mill

506 W. Center St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `4c1a625f-2424-41f1-aca9-0279873ed62e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000896.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The six reinforced concrete storage tanks, built in 1909, dominate the site
- Each tank is approximately 24' in diameter and 85' high
- The bins are circular
- buildings to the west of the concrete elevators include
- The one-story brick buildings have little ornamentation except for some corbelling
- six 80'-high grain elevators, built in 1909

## Footprint mismatch

MAJOR/COMPLEX: matched footprint (18.4x23.6m wavy merged outline) is only the six-tank cluster; contributing one-story brick office/warehouses/mill west of tanks are outside footprint and NOT modelled. Tank array 2x3 at text diameter/height sits inside footprint with margin; footprint likely includes apron/modern connections. Overture height 16m rejected vs text 85ft.

## Gaps

- Contributing brick buildings west outside footprint not modelled (complex; matched footprint is tanks only)
- Text height conflict: S7 85ft vs S8 80ft; used 85ft (25.9m)
- Headhouse/gallery height estimated from photos (total 27.9m)
- Modern metal tanks, leg towers, fertilizer plant and 1980s steel tanks excluded as non-historic
- Exact tank centre spacing inferred from footprint+photos; text gives diameter only
- Model file large (508KB) due to six cylinders; segments reduced 28->16 in iteration 3

## Judge / review summary

_No judge/review summary recorded in index.yaml._
