---
nrhp_ref: '75001590'
nrhp_refs_all:
- '75001590'
name: Boon Brick Store
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 888 Liberty St., NE
gers_id: 04734890-d700-4c2e-945a-d58aceb849ea
status: finished
publishable: true
held_reason: null
lon: -123.03335004
lat: 44.948186379999996
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001590
  review: pipeline/manual-review/75001590-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/75001590.py
model_file: models/oregon/marion/models-by-gers/04734890-d700-4c2e-945a-d58aceb849ea.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03335004
  lat: 44.948186379999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d0cf793224c25ec0abb58bc45f794640a2293bfd20c25ec09671f8495a794640a28b97b81fc25ec08a33d0c65b7946409b9141ee22c25ec09f77634161794640d0cf793224c25ec0abb58bc45f794640
  bbox:
  - -123.0334593
  - 44.9480679
  - -123.0331861
  - 44.9482805
  index_anchor_offset_m: 2.54
---

# 75001590 — Boon Brick Store

888 Liberty St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `04734890-d700-4c2e-945a-d58aceb849ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001590.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Iron shutters/plaster ornament schematic; side walls get inferred windows contrary to blank - noted
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
