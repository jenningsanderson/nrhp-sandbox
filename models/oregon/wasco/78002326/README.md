---
nrhp_ref: '78002326'
nrhp_refs_all:
- '78002326'
name: The Dalles Civic Auditorium
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: E. 4th and Federal Sts.
gers_id: 18291b6e-06aa-4ccb-8353-ea7f4446eb7c
status: finished
publishable: true
held_reason: null
lon: -121.18212691666668
lat: 45.599808016666664
eave_height_m: 10.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002326
  review: pipeline/manual-review/78002326-REVIEW.md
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
source_script: pipeline/manual/78002326.py
model_file: models/oregon/wasco/models-by-gers/18291b6e-06aa-4ccb-8353-ea7f4446eb7c.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18212691666668
  lat: 45.599808016666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000078a7f1c1a14b5ec095fa0d6ec6cc4640a93ddb59aa4b5ec05baf8e88cecc4640fae70e07ae4b5ec0b8fe02e6c6cc46404e2b8540ae4b5ec029bae46ec6cc46401c959ba8a54b5ec063056454becc464078a7f1c1a14b5ec095fa0d6ec6cc4640
  bbox:
  - -121.1825105
  - 45.5995584
  - -121.1817479
  - 45.6000529
  index_anchor_offset_m: 0.31
---

# 78002326 — The Dalles Civic Auditorium

E. 4th and Federal Sts., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `18291b6e-06aa-4ccb-8353-ea7f4446eb7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002326.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
