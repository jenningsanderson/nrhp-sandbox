---
nrhp_ref: '86000293'
nrhp_refs_all:
- '86000293'
name: Kline, Lewis G., Building
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 146 S.W. Second St.
gers_id: 83e15a4a-46d5-4e35-9985-e23a1f656c3f
status: finished
publishable: true
held_reason: null
lon: -123.2605747
lat: 44.56329992
eave_height_m: 8.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000293
  review: pipeline/manual-review/86000293-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000293.py
model_file: models/oregon/benton/models-by-gers/83e15a4a-46d5-4e35-9985-e23a1f656c3f.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.2605747
  lat: 44.56329992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cc86eb07abd05ec02943b00518484640bb91c371aad05ec0345bc3561a48464035e0e297b0d05ec0a9c76c7f1d48464046d50a2eb1d05ec00af0822d1b484640cc86eb07abd05ec02943b00518484640
  bbox:
  - -123.2608142
  - 44.5632331
  - -123.2604031
  - 44.5634002
  index_anchor_offset_m: 3.26
---

# 86000293 — Kline, Lewis G., Building

146 S.W. Second St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `83e15a4a-46d5-4e35-9985-e23a1f656c3f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000293.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
