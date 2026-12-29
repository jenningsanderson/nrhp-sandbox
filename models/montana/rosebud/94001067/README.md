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
