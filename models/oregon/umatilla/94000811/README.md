---
nrhp_ref: '94000811'
nrhp_refs_all:
- '94000811'
name: Reese and Redman General Merchandise Store
state: oregon
county: Umatilla
county_slug: umatilla
city: Adams
address: 130 S. Main St.
gers_id: 86d22e9e-f380-45ee-bfe9-63d4916fedb9
status: finished
publishable: true
held_reason: null
lon: -118.56343627142857
lat: 45.76648538571429
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000811
  review: pipeline/manual-review/94000811-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94000811.py
model_file: models/oregon/umatilla/models-by-gers/86d22e9e-f380-45ee-bfe9-63d4916fedb9.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.56343627142857
  lat: 45.76648538571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000010655efd0ea45dc03f45c4831ce24640bb88a53712a45dc009bc38961ce246405664744012a45dc046b247a819e2464053a2db010da45dc0c3013e8919e246403b4904f40ca45dc0cd27863f1ee2464093e755f80ea45dc0f1a1444b1ee2464010655efd0ea45dc03f45c4831ce24640
  bbox:
  - -118.563614
  - 45.7664043
  - -118.5632906
  - 45.7665495
  index_anchor_offset_m: 3.95
---

# 94000811 — Reese and Redman General Merchandise Store

130 S. Main St., Adams, Umatilla County, Oregon.

Status **finished**. GERS `86d22e9e-f380-45ee-bfe9-63d4916fedb9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000811.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
