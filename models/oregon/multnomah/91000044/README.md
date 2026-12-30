---
nrhp_ref: '91000044'
nrhp_refs_all:
- '91000044'
name: Regent Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1975 NW. Everett St.
gers_id: 7aa99234-60d1-41d1-879d-d2e9a24c156b
status: finished
publishable: true
held_reason: null
lon: -122.6919089
lat: 45.525227408333336
eave_height_m: 15.5
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000044
  review: pipeline/manual-review/91000044-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000044.py
model_file: models/oregon/multnomah/models-by-gers/7aa99234-60d1-41d1-879d-d2e9a24c156b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6919089
  lat: 45.525227408333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c0000002ef87eb449ac5ec087f8872d3dc34640ebe5779a4cac5ec016855d143dc34640cd599f724cac5ec00ffbf32334c34640ada1d45e44ac5ec0e5d76a6a34c34640428fbd8344ac5ec0f9b369b63cc3464018aeb3c645ac5ec0d539abaa3cc34640a14ca3c945ac5ec02e2350583dc34640230e7e8747ac5ec064acdb453dc346401ddb7c6d47ac5ec0fbdfb65b37c346408dbb9c6d49ac5ec0c628194a37c3464093ee9d8749ac5ec0b177352f3dc346402ef87eb449ac5ec087f8872d3dc34640
  bbox:
  - -122.6921755
  - 45.5250287
  - -122.691673
  - 45.5253096
  index_anchor_offset_m: 13.39
---

# 91000044 — Regent Apartments

1975 NW. Everett St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7aa99234-60d1-41d1-879d-d2e9a24c156b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000044.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
