---
nrhp_ref: '78002321'
nrhp_refs_all:
- '78002321'
name: Postal Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 510 SW 3rd Ave.
gers_id: 2d952b39-1945-4c59-b7d0-dba82a02a2f1
status: finished
publishable: true
held_reason: null
lon: -122.67467495
lat: 45.51931820000001
eave_height_m: 17.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002321
  review: pipeline/manual-review/78002321-REVIEW.md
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
source_script: pipeline/manual/78002321.py
model_file: models/oregon/multnomah/models-by-gers/2d952b39-1945-4c59-b7d0-dba82a02a2f1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67467495
  lat: 45.51931820000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000be9877e62fab5ec06e9d24027ac24640a5c63a0b31ab5ec053f245d675c24640c065040a2bab5ec07e4f519a72c246405c339ead28ab5ec0cd4301367bc246400cf43faf2eab5ec0a2e6f5717ec24640be9877e62fab5ec06e9d24027ac24640
  bbox:
  - -122.6748684
  - 45.5191224
  - -122.6743578
  - 45.5194838
  index_anchor_offset_m: 5.48
---

# 78002321 — Postal Building

510 SW 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2d952b39-1945-4c59-b7d0-dba82a02a2f1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002321.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
