---
nrhp_ref: '88001035'
nrhp_refs_all:
- '88001035'
name: Blank, Stephen and Parthena M., House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 2117 A St.
gers_id: 5757ed6b-6b0d-4941-b5db-3b7a455e3e56
status: finished
publishable: true
held_reason: null
lon: -123.1136247
lat: 45.5215422
eave_height_m: 6.1
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001035
  review: pipeline/manual-review/88001035-REVIEW.md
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
source_script: pipeline/manual/88001035.py
model_file: models/oregon/washington/models-by-gers/5757ed6b-6b0d-4941-b5db-3b7a455e3e56.gltf
index: models/oregon/washington/index.yaml
---

# 88001035 — Blank, Stephen and Parthena M., House

2117 A St., Forest Grove, Washington County, Oregon.

Status **finished**. GERS `5757ed6b-6b0d-4941-b5db-3b7a455e3e56`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001035.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- East additions modelled as one 1.5-story volume (text: two additions); porch southern third lost per text, modelled present length
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
