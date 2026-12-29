---
nrhp_ref: '82003173'
nrhp_refs_all:
- '82003173'
name: Fort Connah Site
state: montana
county: Lake
county_slug: lake
city: Post Creek
address: US 93
gers_id: f335be51-a1d9-4cfd-a0c6-c22a6251e647
status: finished
publishable: true
held_reason: null
lon: -114.08820484399996
lat: 47.405588210000076
eave_height_m: 2.45
total_height_m: 4.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003173
  review: pipeline/manual-review/82003173-REVIEW.md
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
source_script: pipeline/manual/82003173.py
model_file: models/montana/lake/models-by-gers/f335be51-a1d9-4cfd-a0c6-c22a6251e647.gltf
index: models/montana/lake/index.yaml
---

# 82003173 — Fort Connah Site

US 93, Post Creek, Lake County, Montana.

Status **finished**. GERS `f335be51-a1d9-4cfd-a0c6-c22a6251e647`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003173.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- ML footprint 8.6x6.0m oversize vs nominal 24x16ft; labelled
- Gravesite parcel not modeled
- Log channelling as course bands

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/82003173-REVIEW.md`._
