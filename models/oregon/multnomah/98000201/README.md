---
nrhp_ref: '98000201'
nrhp_refs_all:
- '98000201'
name: Jeanne Manor Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1431 SW Park Ave.
gers_id: f7f13864-93ed-4be2-976b-bde1ca62f6d0
status: finished
publishable: true
held_reason: null
lon: -122.6840823
lat: 45.5146945
eave_height_m: 23.6
total_height_m: 25.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000201
  review: pipeline/manual-review/98000201-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/98000201.py
model_file: models/oregon/multnomah/models-by-gers/f7f13864-93ed-4be2-976b-bde1ca62f6d0.gltf
index: models/oregon/multnomah/index.yaml
---

# 98000201 — Jeanne Manor Apartment Building

1431 SW Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f7f13864-93ed-4be2-976b-bde1ca62f6d0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000201.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
