---
nrhp_ref: '80003330'
nrhp_refs_all:
- '80003330'
name: Heryford Brothers Building
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 524 Center St.
gers_id: cf56923f-7e3a-477a-8f0b-298c8d832ad6
status: finished
publishable: true
held_reason: null
lon: -120.34564768571428
lat: 42.18976445714286
eave_height_m: 12.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003330
  review: pipeline/manual-review/80003330-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003330.py
model_file: models/oregon/lake/models-by-gers/cf56923f-7e3a-477a-8f0b-298c8d832ad6.gltf
index: models/oregon/lake/index.yaml
anchor:
  lon: -120.34564768571428
  lat: 42.18976445714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e6e555421c165ec00551f701481845407ad33e671c165ec024dbaff14f184540bf98d29f22165ec042f45abf4f1845406508b60023165ec0c57652ba4f1845404d98d5e022165ec0601e32e5431845408ccb02371c165ec084c6021544184540e6e555421c165ec00551f70148184540
  bbox:
  - -120.3458864
  - 42.189572
  - -120.3454721
  - 42.1899397
  index_anchor_offset_m: 6.27
---

# 80003330 — Heryford Brothers Building

524 Center St., Lakeview, Lake County, Oregon.

Status **finished**. GERS `cf56923f-7e3a-477a-8f0b-298c8d832ad6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003330.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
