---
nrhp_ref: '83004174'
nrhp_refs_all:
- '83004174'
name: Lane County Clerk's Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 740 W. 13th Ave.
gers_id: 30269477-96b5-47af-b67f-535b07362ffd
status: finished
publishable: true
held_reason: null
lon: -123.10370780000001
lat: 44.04488474
eave_height_m: 3.4
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004174
  review: pipeline/manual-review/83004174-REVIEW.md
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
source_script: pipeline/manual/83004174.py
model_file: models/oregon/lane/models-by-gers/30269477-96b5-47af-b67f-535b07362ffd.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.10370780000001
  lat: 44.04488474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b38ef4b3a2c65ec0513e4ee2bd0546405f9099b0a2c65ec0fd1f1620c00546405f002bd1a3c65ec0279fc321c0054640b2fe85d4a3c65ec07bbdfbe3bd054640b38ef4b3a2c65ec0513e4ee2bd054640
  bbox:
  - -123.1037494
  - 44.0448573
  - -123.1036798
  - 44.0449259
  index_anchor_offset_m: 0.93
---

# 83004174 — Lane County Clerk's Building

740 W. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `30269477-96b5-47af-b67f-535b07362ffd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83004174.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
