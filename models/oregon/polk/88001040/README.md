---
nrhp_ref: '88001040'
nrhp_refs_all:
- '88001040'
name: Eldridge, Kersey C., House
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 675 Monmouth St.
gers_id: 9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8
status: finished
publishable: true
held_reason: null
lon: -123.19319885555556
lat: 44.8509058
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001040
  review: pipeline/manual-review/88001040-REVIEW.md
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
source_script: pipeline/manual/88001040.py
model_file: models/oregon/polk/models-by-gers/9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.19319885555556
  lat: 44.8509058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000006027501f5ccc5ec06c2002b3e76c464048ce78115ccc5ec0c95e4ab8eb6c4640e8ab9ad65ccc5ec046dc52bdeb6c4640898c58d55ccc5ec0c9e88024ec6c4640b2c34e675dcc5ec01ce7db27ec6c4640dc42fc685dcc5ec0bd265aa8eb6c46403a596abd5fcc5ec0c95e4ab8eb6c46408852d6ca5fcc5ec0dd932ccce76c46406027501f5ccc5ec06c2002b3e76c4640
  bbox:
  - -123.1933467
  - 44.8508209
  - -123.1931194
  - 44.8509569
  index_anchor_offset_m: 3.71
---

# 88001040 — Eldridge, Kersey C., House

675 Monmouth St., Independence, Polk County, Oregon.

Status **finished**. GERS `9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001040.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
