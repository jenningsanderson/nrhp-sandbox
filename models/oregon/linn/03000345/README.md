---
nrhp_ref: '03000345'
nrhp_refs_all:
- '03000345'
name: Wigle, Abraham and Mary, House
state: oregon
county: Linn
county_slug: linn
city: Harrisburg
address: 34050 Belts Dr.
gers_id: b2122389-d638-4f66-8cc8-d655c62bcbaf
status: finished
publishable: true
held_reason: null
lon: -123.02507482857143
lat: 44.30137132857143
eave_height_m: 4.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000345
  review: pipeline/manual-review/03000345-REVIEW.md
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
source_script: pipeline/manual/03000345.py
model_file: models/oregon/linn/models-by-gers/b2122389-d638-4f66-8cc8-d655c62bcbaf.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.02507482857143
  lat: 44.30137132857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000028f224e99ac15ec0fce7c47993264640ec014e4a9cc15ec0d86d066e93264640b045c1429cc15ec098569e9b9126464035eb313699c15ec09e899fb59126464082e49d4399c15ec0c0f7edda942646403a2f04ef9ac15ec0497fd4cb9426464028f224e99ac15ec0fce7c47993264640
  bbox:
  - -123.0251642
  - 44.3013186
  - -123.0249763
  - 44.3014177
  index_anchor_offset_m: 2.6
---

# 03000345 — Wigle, Abraham and Mary, House

34050 Belts Dr., Harrisburg, Linn County, Oregon.

Status **finished**. GERS `b2122389-d638-4f66-8cc8-d655c62bcbaf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000345.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
