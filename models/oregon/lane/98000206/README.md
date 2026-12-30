---
nrhp_ref: '98000206'
nrhp_refs_all:
- '98000206'
name: Shinn, Horace J. and Ann S., Cottage
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 1308 Ash Ave.
gers_id: 3071015b-2e36-4da7-a180-ce5013f64b71
status: finished
publishable: true
held_reason: null
lon: -123.07066668888888
lat: 43.798761444444445
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000206
  review: pipeline/manual-review/98000206-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint merged/oversize vs nomination cottage
  gaps_count: 1
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98000206.py
model_file: models/oregon/lane/models-by-gers/3071015b-2e36-4da7-a180-ce5013f64b71.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.07066668888888
  lat: 43.798761444444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000900000056197c5086c45ec004e621533ee645404af8945286c45ec000c5c89239e6454051aa33ad83c45ec04286449039e645405dcb1aab83c45ec08d3ff61f3ee645406e19cb4f85c45ec022ffcc203ee645400ffa884e85c45ec0f1129cfa40e64540202e94a787c45ec0af5120fd40e64540b5ed6aa887c45ec099a5f8533ee6454056197c5086c45ec004e621533ee64540
  bbox:
  - -123.0707799
  - 43.7986317
  - -123.0705364
  - 43.7988583
  index_anchor_offset_m: 2.66
---

# 98000206 — Shinn, Horace J. and Ann S., Cottage

1308 Ash Ave., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `3071015b-2e36-4da7-a180-ce5013f64b71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000206.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint merged/oversize vs nomination cottage

## Gaps

- NW merged block not modelled; shared polygon split needed

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/98000206-REVIEW.md`._
