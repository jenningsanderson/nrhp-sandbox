---
nrhp_ref: '94001067'
nrhp_refs_all:
- '94001067'
name: Bookman, J. A., General Store
state: montana
county: Rosebud
county_slug: rosebud
city: Ingomar
address: Main St.
gers_id: b12993ba-f23a-4816-a2cb-69ea10e88da4
status: finished
publishable: true
held_reason: null
lon: -107.375419
lat: 46.577512
eave_height_m: 5.55
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001067
  review: pipeline/manual-review/94001067-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94001067.py
model_file: models/montana/rosebud/models-by-gers/b12993ba-f23a-4816-a2cb-69ea10e88da4.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -107.37541102857143
  lat: 46.57746148571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000007000000279b17cc04d85ac0ccb8a981e6494740daa1abbe04d85ac0df1edf39ef494740a87e94c709d85ac0c1d72148ef4947404e7b4ace09d85ac0db87bce5ea4947408c15359806d85ac0764c82dcea4947403212eb9e06d85ac04936b286e6494740279b17cc04d85ac0ccb8a981e6494740
  bbox:
  - -107.3755985
  - 46.577347
  - -107.3752896
  - 46.5776148
  index_anchor_offset_m: 5.62
---

# 94001067 — Bookman, J. A., General Store

Main St., Ingomar, Rosebud County, Montana.

Status **finished**. GERS `b12993ba-f23a-4816-a2cb-69ea10e88da4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001067.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Shared polygon with bank south block; split/redraw needed for clean GERS
- Bank 94001069 model sits on 56b80823 USPS polygon east -- rematch flagged, untouched here
- Diamond accents simplified blocks, no signage lettering

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/94001067-REVIEW.md`._
