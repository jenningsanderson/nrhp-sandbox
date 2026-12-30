---
nrhp_ref: '87001469'
nrhp_refs_all:
- '87001469'
name: Balch Hotel
state: oregon
county: Wasco
county_slug: wasco
city: Dufur
address: 40 S. Main
gers_id: e94d82d0-5d1a-4eb5-b948-ba92002bd717
status: finished
publishable: true
held_reason: null
lon: -121.13123506
lat: 45.45044318
eave_height_m: 10.5
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001469
  review: pipeline/manual-review/87001469-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001469.py
model_file: models/oregon/wasco/models-by-gers/e94d82d0-5d1a-4eb5-b948-ba92002bd717.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.13123506
  lat: 45.45044318
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000000290245264485ec091e79f85a9b94640d6e7c5e468485ec06263038ea9b946402ae620e868485ec0a5a6b805a6b94640568e7f5564485ec0d52a55fda5b946400290245264485ec091e79f85a9b94640
  bbox:
  - -121.131403
  - 45.4503781
  - -121.1311231
  - 45.4504869
  index_anchor_offset_m: 2.49
---

# 87001469 — Balch Hotel

40 S. Main, Dufur, Wasco County, Oregon.

Status **finished**. GERS `e94d82d0-5d1a-4eb5-b948-ba92002bd717`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001469.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
