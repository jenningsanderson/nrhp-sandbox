---
nrhp_ref: '86000584'
nrhp_refs_all:
- '86000584'
name: Camp Paxson Boy Scout Camp (24MO77)
state: montana
county: Missoula
county_slug: missoula
city: Lolo National Forest
address: Seeley Lake
gers_id: 87224841-f1df-4258-b8c3-e6e78b87ca04
status: finished
publishable: true
held_reason: null
lon: -113.51859902199999
lat: 47.18719015000005
eave_height_m: 3.1
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000584
  review: pipeline/manual-review/86000584-REVIEW.md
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
source_script: pipeline/manual/86000584.py
model_file: models/montana/missoula/models-by-gers/87224841-f1df-4258-b8c3-e6e78b87ca04.gltf
index: models/montana/missoula/index.yaml
---

# 86000584 — Camp Paxson Boy Scout Camp (24MO77)

Seeley Lake, Lolo National Forest, Missoula County, Montana.

Status **finished**. GERS `87224841-f1df-4258-b8c3-e6e78b87ca04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000584.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Main lodge only; other 19 contributing log structures not modeled
- Irregular ML polygon under-traces nominal 76x60ft lodge; roof prism simplified
- Entry porch slab/posts removed by judge (floating); door panels remain

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/86000584-REVIEW.md`._
