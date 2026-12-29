---
nrhp_ref: '91001553'
nrhp_refs_all:
- '91001553'
name: Brown Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 807 SW. Fourteenth Ave.
gers_id: f90ab17b-c0b0-42a3-8e50-b0d033a69587
status: finished
publishable: true
held_reason: null
lon: -122.687068
lat: 45.5203186
eave_height_m: 16.4
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001553
  review: pipeline/manual-review/91001553-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/91001553.py
model_file: models/oregon/multnomah/models-by-gers/f90ab17b-c0b0-42a3-8e50-b0d033a69587.gltf
index: models/oregon/multnomah/index.yaml
---

# 91001553 — Brown Apartments

807 SW. Fourteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f90ab17b-c0b0-42a3-8e50-b0d033a69587`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001553.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Volumes rooted in rotated U footprint (approx. wing widths); garland friezes simplified to entablature bands
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
