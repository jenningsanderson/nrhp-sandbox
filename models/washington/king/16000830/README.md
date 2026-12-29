---
nrhp_ref: '16000830'
nrhp_refs_all:
- '16000830'
name: Bon Marche Department Store
state: washington
county: King
county_slug: king
city: Seattle
address: 300 Pine St.
gers_id: 4649a983-bf5d-4bfb-aef0-60f606cd6929
status: finished
publishable: true
held_reason: null
lon: -122.3385983
lat: 47.6114097
eave_height_m: 40.5
total_height_m: 44.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000830
  review: pipeline/manual-review/16000830-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/16000830.py
model_file: models/washington/king/models-by-gers/4649a983-bf5d-4bfb-aef0-60f606cd6929.gltf
index: models/washington/king/index.yaml
---

# 16000830 — Bon Marche Department Store

300 Pine St., Seattle, King County, Washington.

Status **finished**. GERS `4649a983-bf5d-4bfb-aef0-60f606cd6929`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000830.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 49m/floors7 rejected vs text floor heights sum 40.5m
- Art Deco spandrel/medallion ornament simplified to bands/stair bays
- Skybridge to garage not modelled

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
