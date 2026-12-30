---
nrhp_ref: '87000384'
nrhp_refs_all:
- '87000384'
name: Londershausen House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 309 Main St.
gers_id: 68f1a0d3-312f-483a-87b7-f5ce85b71df8
status: finished
publishable: true
held_reason: null
lon: -123.07747844000001
lat: 45.22117968
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000384
  review: pipeline/manual-review/87000384-REVIEW.md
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
source_script: pipeline/manual/87000384.py
model_file: models/oregon/yamhill/models-by-gers/68f1a0d3-312f-483a-87b7-f5ce85b71df8.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07747844000001
  lat: 45.22117968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000834e081df4c45ec0374cd98e4e9c4640bea83869f5c45ec0fa974979529c46408d919158f7c45ec0653acf33519c46401d97cc0cf6c45ec0a3ee5e494d9c4640834e081df4c45ec0374cd98e4e9c4640
  bbox:
  - -123.0775968
  - 45.2211086
  - -123.0773995
  - 45.2212669
  index_anchor_offset_m: 1.79
---

# 87000384 — Londershausen House

309 Main St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `68f1a0d3-312f-483a-87b7-f5ce85b71df8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000384.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Diamond window not literal; survey text brief
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
