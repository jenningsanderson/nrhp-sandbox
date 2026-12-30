---
nrhp_ref: '74001676'
nrhp_refs_all:
- '74001676'
name: Barclay, Dr. Forbes, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 719 Center St.
gers_id: 2466be03-9c89-42f4-b5f6-84928e60044d
status: finished
publishable: true
held_reason: null
lon: -122.60557592
lat: 45.35756394
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001676.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001676.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001676
  review: pipeline/manual-review/74001676-REVIEW.md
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
source_script: pipeline/manual/74001676.py
model_file: models/oregon/clackamas/models-by-gers/2466be03-9c89-42f4-b5f6-84928e60044d.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60557592
  lat: 45.35756394
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005517f032c3a65ec08a3e1f65c4ad464086a460d7c0a65ec0204ce548c2ad464039245a97bfa65ec03c2b0e0cc5ad46400897e9f2c1a65ec0115e7127c7ad46405517f032c3a65ec08a3e1f65c4ad4640
  bbox:
  - -122.605664
  - 45.3574916
  - -122.6054438
  - 45.3576402
  index_anchor_offset_m: 1.74
---

# 74001676 — Barclay, Dr. Forbes, House

719 Center St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `2466be03-9c89-42f4-b5f6-84928e60044d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001676.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
