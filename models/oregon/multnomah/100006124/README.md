---
nrhp_ref: '100006124'
nrhp_refs_all:
- '100006124'
name: Pallay Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 631 SE Taylor St.
gers_id: 8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b
status: finished
publishable: true
held_reason: null
lon: -122.6589244
lat: 45.5153399
eave_height_m: 11.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006124
  review: pipeline/manual-review/100006124-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100006124.py
model_file: models/oregon/multnomah/models-by-gers/8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b.gltf
index: models/oregon/multnomah/index.yaml
---

# 100006124 — Pallay Apartments

631 SE Taylor St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006124.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- SUBSTITUTE: NPS Text/Photos PDFs not digitized (stub); Oregon SHPO nomination copy used and labelled

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
