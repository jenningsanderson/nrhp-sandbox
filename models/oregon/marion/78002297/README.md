---
nrhp_ref: '78002297'
nrhp_refs_all:
- '78002297'
name: Adolph, Samuel, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 2493 State St.
gers_id: f9eb3850-d2c7-4805-8047-360ab5252560
status: finished
publishable: true
held_reason: null
lon: -123.01029264444443
lat: 44.93293436666667
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002297
  review: pipeline/manual-review/78002297-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002297.py
model_file: models/oregon/marion/models-by-gers/f9eb3850-d2c7-4805-8047-360ab5252560.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.01029264444443
  lat: 44.93293436666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000a9296e81a9c05ec016139b8f6b77464002b7eee6a9c05ec0ffa8f2e269774640627da8d9a8c05ec0a0e8706369774640d923d40ca9c05ec03694da8b6877464087cf8c34a7c05ec0fbc3e0ab67774640d59d8257a6c05ec03a3135536b774640f1c4628aa8c05ec0b1ebcd5e6c774640688297cfa8c05ec05e7de13a6b774640a9296e81a9c05ec016139b8f6b774640
  bbox:
  - -123.01037
  - 44.9328513
  - -123.0101527
  - 44.9329947
  index_anchor_offset_m: 2.48
---

# 78002297 — Adolph, Samuel, House

2493 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `f9eb3850-d2c7-4805-8047-360ab5252560`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002297.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
