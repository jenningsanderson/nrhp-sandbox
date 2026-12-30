---
nrhp_ref: '89000091'
nrhp_refs_all:
- '89000091'
name: Frigidaire Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 230 E. Burnside
gers_id: 180dd67b-e0ec-4eec-ae85-a9f51feba647
status: finished
publishable: true
held_reason: null
lon: -122.66310691999999
lat: 45.522672420000006
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000091
  review: pipeline/manual-review/89000091-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000091.py
model_file: models/oregon/multnomah/models-by-gers/180dd67b-e0ec-4eec-ae85-a9f51feba647.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66310691999999
  lat: 45.522672420000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000072a197f672aa5ec056606d31e4c24640f8df4a766caa5ec038eb9d1be4c246400a06216a6caa5ec046f6f708ebc2464084c76dea72aa5ec0646bc71eebc2464072a197f672aa5ec056606d31e4c24640
  bbox:
  - -122.6632668
  - 45.5225863
  - -122.6628671
  - 45.5228003
  index_anchor_offset_m: 3.88
---

# 89000091 — Frigidaire Building

230 E. Burnside, Portland, Multnomah County, Oregon.

Status **finished**. GERS `180dd67b-e0ec-4eec-ae85-a9f51feba647`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000091.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
