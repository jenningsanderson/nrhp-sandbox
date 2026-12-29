---
nrhp_ref: '87001533'
nrhp_refs_all:
- '87001533'
name: Corvallis Hotel
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 201--211 S.W. Second St.
gers_id: a78c2058-2ddf-4cb7-8472-e8b2a7df9252
status: finished
publishable: true
held_reason: null
lon: -123.260128
lat: 44.562817
eave_height_m: 14.3
total_height_m: 14.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001533
  review: pipeline/manual-review/87001533-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 30.5x24.1m rotated; west 24.1m/6 bays + north 30.5m/8 bays matches text;
    fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001533.py
model_file: models/oregon/benton/models-by-gers/a78c2058-2ddf-4cb7-8472-e8b2a7df9252.gltf
index: models/oregon/benton/index.yaml
---

# 87001533 — Corvallis Hotel

201--211 S.W. Second St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `a78c2058-2ddf-4cb7-8472-e8b2a7df9252`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001533.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 30.5x24.1m rotated; west 24.1m/6 bays + north 30.5m/8 bays matches text; fit good.

## Gaps

- Modillions/rinceau simplified to bands; awnings/signs not modelled; height from 4 floors

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
