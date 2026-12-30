---
nrhp_ref: '100005333'
nrhp_refs_all:
- '100005333'
name: Williams Avenue YWCA
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6 North Tillamook St.
gers_id: d9014cff-e3b6-40cb-9795-552358bbc169
status: finished
publishable: true
held_reason: null
lon: -122.66698566
lat: 45.53790312
eave_height_m: 4.7
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005333
  review: pipeline/manual-review/100005333-REVIEW.md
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
source_script: pipeline/manual/100005333.py
model_file: models/oregon/multnomah/models-by-gers/d9014cff-e3b6-40cb-9795-552358bbc169.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66698566
  lat: 45.53790312
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000048403b96adaa5ec02b8a5759dbc44640bcff345ab3aa5ec02b8a5759dbc44640bcff345ab3aa5ec0fdb50600d8c4464048403b96adaa5ec0fdb50600d8c4464048403b96adaa5ec02b8a5759dbc44640
  bbox:
  - -122.6671968
  - 45.5378418
  - -122.6668449
  - 45.537944
  index_anchor_offset_m: 2.97
---

# 100005333 — Williams Avenue YWCA

6 North Tillamook St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d9014cff-e3b6-40cb-9795-552358bbc169`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005333.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
