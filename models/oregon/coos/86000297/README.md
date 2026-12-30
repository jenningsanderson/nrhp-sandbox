---
nrhp_ref: '86000297'
nrhp_refs_all:
- '86000297'
name: Coos Bay Carnegie Library
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 515 Market St.
gers_id: 382dbca6-62cb-4c89-847a-f620be48fd6e
status: finished
publishable: true
held_reason: null
lon: -124.21732189999999
lat: 43.3692301
eave_height_m: 6.3
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000297
  review: pipeline/manual-review/86000297-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint main 21.5x12.6m + north portico bump 7x2.4m matches text/photo; fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000297.py
model_file: models/oregon/coos/models-by-gers/382dbca6-62cb-4c89-847a-f620be48fd6e.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21732189999999
  lat: 43.3692301
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000357a3540e90d5fc03743609b43af4540b2c3f3adea0d5fc03743609b43af4540b2c3f3adea0d5fc0d9603cde3faf4540664f5d54e60d5fc0d9603cde3faf4540664f5d54e60d5fc03743609b43af45408390e2d2e70d5fc03743609b43af45408390e2d2e70d5fc0a269e44e44af4540357a3540e90d5fc0a269e44e44af4540357a3540e90d5fc03743609b43af4540
  bbox:
  - -124.2174487
  - 43.3691366
  - -124.2171832
  - 43.3692721
  index_anchor_offset_m: 4.06
---

# 86000297 — Coos Bay Carnegie Library

515 Market St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `382dbca6-62cb-4c89-847a-f620be48fd6e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000297.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint main 21.5x12.6m + north portico bump 7x2.4m matches text/photo; fit good.

## Gaps

- Dentils/portal grille simplified; chimney in photo modelled small

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
