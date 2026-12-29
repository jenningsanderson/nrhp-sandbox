---
nrhp_ref: '90001591'
nrhp_refs_all:
- '90001591'
name: Wheeldon Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 910 SW. Park Ave.
gers_id: 912368dd-9542-440d-9e4a-6b4305f14e51
status: finished
publishable: true
held_reason: null
lon: -122.6812507
lat: 45.5180311
eave_height_m: 15.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001591
  review: pipeline/manual-review/90001591-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001591.py
model_file: models/oregon/multnomah/models-by-gers/912368dd-9542-440d-9e4a-6b4305f14e51.gltf
index: models/oregon/multnomah/index.yaml
---

# 90001591 — Wheeldon Apartment Building

910 SW. Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `912368dd-9542-440d-9e4a-6b4305f14e51`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001591.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
