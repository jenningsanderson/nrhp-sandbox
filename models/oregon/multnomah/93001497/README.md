---
nrhp_ref: '93001497'
nrhp_refs_all:
- '93001497'
name: Yeon Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 522 SW. Fifth Ave.
gers_id: 3f846484-ff93-4ce8-9c38-beaad8fb9ff7
status: finished
publishable: true
held_reason: null
lon: -122.67681155
lat: 45.5196501375
eave_height_m: 60.0
total_height_m: 61.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001497
  review: pipeline/manual-review/93001497-REVIEW.md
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
source_script: pipeline/manual/93001497.py
model_file: models/oregon/multnomah/models-by-gers/3f846484-ff93-4ce8-9c38-beaad8fb9ff7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67681155
  lat: 45.5196501375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000f5b5d37b4fab5ec04497811486c24640945c0f7052ab5ec02c4f7ba587c2464088ae55cc52ab5ec0f7f9394f86c246406479b2f652ab5ec03f085cb285c2464069d48dc154ab5ec0c518fd0d7fc246407e575fb84eab5ec0c1f16bda7bc24640df7f75664cab5ec02728ea7184c24640f5b5d37b4fab5ec04497811486c24640
  bbox:
  - -122.6770481
  - 45.5194047
  - -122.6765381
  - 45.5197646
  index_anchor_offset_m: 7.39
---

# 93001497 — Yeon Building

522 SW. Fifth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3f846484-ff93-4ce8-9c38-beaad8fb9ff7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001497.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
