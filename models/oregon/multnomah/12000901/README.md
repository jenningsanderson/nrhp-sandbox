---
nrhp_ref: '12000901'
nrhp_refs_all:
- '12000901'
name: Sengstake Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 310 NW Broadway
gers_id: 5d1de850-70dd-4e50-8cfd-3c78a405e748
status: finished
publishable: true
held_reason: null
lon: -122.6773051
lat: 45.5254107
eave_height_m: 11.0
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000901
  review: pipeline/manual-review/12000901-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000901.py
model_file: models/oregon/multnomah/models-by-gers/5d1de850-70dd-4e50-8cfd-3c78a405e748.gltf
index: models/oregon/multnomah/index.yaml
---

# 12000901 — Sengstake Building

310 NW Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `5d1de850-70dd-4e50-8cfd-3c78a405e748`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000901.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
