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
lon: -122.33859828421052
lat: 47.61140967894737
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
anchor:
  lon: -122.33859828421052
  lat: 47.61140967894737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 010300000001000000130000009a07b0c8af955ec00654eef439ce4740b2d6506aaf955ec095fa682739ce47404e147c2eae955ec0f093597336ce4740c048c384ac955ec06f6589ce32ce4740cc6c46bcab955ec010012c9732ce4740575f5d15a8955ec0afbe709d35ce4740433e43939f955ec011f637b23cce4740a83462669f955ec0fe28eacc3dce4740e3bca4d6a0955ec08bd761f140ce4740b80375caa3955ec04d5f196547ce474088348529a5955ec0045f2c674ace4740db60f250a5955ec0e67393bd4ace4740f6059909ab955ec0a4b5584057ce4740789cfddcab955ec0d395198057ce474014877d4cb5955ec0070abc934fce4740a2dc6c62b7955ec0202ae8514cce47400718a76bb7955ec0c2f9d4b14ace47409793abb3b5955ec0949b4dec46ce47409a07b0c8af955ec00654eef439ce4740
  bbox:
  - -122.3393201
  - 47.6109189
  - -122.337854
  - 47.6120453
  index_anchor_offset_m: 0.0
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
