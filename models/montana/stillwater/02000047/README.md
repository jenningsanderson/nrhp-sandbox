---
nrhp_ref: '02000047'
nrhp_refs_all:
- '02000047'
name: Halfway House
state: montana
county: Stillwater
county_slug: stillwater
city: Columbus
address: 3951 MT 78
gers_id: 4304bf9d-35b0-4236-a3da-75b8f5a80bdd
status: finished
publishable: true
held_reason: null
lon: -109.33323351499996
lat: 45.56879031300008
eave_height_m: 6.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000047
  review: pipeline/manual-review/02000047-REVIEW.md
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
source_script: pipeline/manual/02000047.py
model_file: models/montana/stillwater/models-by-gers/4304bf9d-35b0-4236-a3da-75b8f5a80bdd.gltf
index: models/montana/stillwater/index.yaml
---

# 02000047 — Halfway House

3951 MT 78, Columbus, Stillwater County, Montana.

Status **finished**. GERS `4304bf9d-35b0-4236-a3da-75b8f5a80bdd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000047.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint merges house+porch+additions; porch wrap simplified to E front
- Chicken coop/garage outbuildings not modeled
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/02000047-REVIEW.md`._
