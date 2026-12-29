---
nrhp_ref: '13000806'
nrhp_refs_all:
- '13000806'
name: Enterprise Public Library
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 101 NE. 1st St.
gers_id: a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5
status: finished
publishable: true
held_reason: null
lon: -117.2760307
lat: 45.4257716
eave_height_m: 6.5
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000806
  review: pipeline/manual-review/13000806-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/13000806.py
model_file: models/oregon/wallowa/models-by-gers/a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5.gltf
index: models/oregon/wallowa/index.yaml
---

# 13000806 — Enterprise Public Library

101 NE. 1st St., Enterprise, Wallowa County, Oregon.

Status **finished**. GERS `a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000806.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Separate Photos PDF not digitized; embedded Text photos viewed
- Unseen elevations inferred plain from footprint; secondary bay rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
