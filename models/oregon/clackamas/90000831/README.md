---
nrhp_ref: '90000831'
nrhp_refs_all:
- '90000831'
name: Bates, John M. and Elizabeth, House No. 3
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 16884 SW. Bryant Rd.
gers_id: 0fd6ba98-a8c3-4ca2-b25f-8201dd2833e5
status: finished
publishable: true
held_reason: null
lon: -122.72237261818182
lat: 45.403427099999995
eave_height_m: 3.4
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000831
  review: pipeline/manual-review/90000831-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000831.py
model_file: models/oregon/clackamas/models-by-gers/0fd6ba98-a8c3-4ca2-b25f-8201dd2833e5.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.72237261818182
  lat: 45.403427099999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000095b2b1b739ae5ec08d028e4ea7b3464034fa2c2a3dae5ec075c0bf52a7b346405e79da2b3dae5ec005114eb0a4b34640e71d02a23bae5ec0db91a0aea4b34640119dafa33bae5ec08fb81160a2b346402e3df5a33cae5ec02478e860a2b34640221c0ea63cae5ec0e466b8019fb34640a1b9f3693aae5ec0262834ff9eb34640addada673aae5ec0120df736a2b34640e8b00cbb39ae5ec07d4d2036a2b3464095b2b1b739ae5ec08d028e4ea7b34640
  bbox:
  - -122.7224836
  - 45.4032897
  - -122.7222728
  - 45.4035438
  index_anchor_offset_m: 3.21
---

# 90000831 — Bates, John M. and Elizabeth, House No. 3

16884 SW. Bryant Rd., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `0fd6ba98-a8c3-4ca2-b25f-8201dd2833e5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000831.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
