---
nrhp_ref: '92000089'
nrhp_refs_all:
- '92000089'
name: Lauer Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 323--337 NW. Seventeenth Ave.
gers_id: 8b52f3bc-dd1f-4562-824c-044959efa9c1
status: finished
publishable: true
held_reason: null
lon: -122.6885254
lat: 45.5254851
eave_height_m: 6.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000089
  review: pipeline/manual-review/92000089-REVIEW.md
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
source_script: pipeline/manual/92000089.py
model_file: models/oregon/multnomah/models-by-gers/8b52f3bc-dd1f-4562-824c-044959efa9c1.gltf
index: models/oregon/multnomah/index.yaml
---

# 92000089 — Lauer Apartment Building

323--337 NW. Seventeenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8b52f3bc-dd1f-4562-824c-044959efa9c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000089.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
