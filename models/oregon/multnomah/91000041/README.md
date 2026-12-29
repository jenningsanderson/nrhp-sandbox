---
nrhp_ref: '91000041'
nrhp_refs_all:
- '91000041'
name: Biltmore Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2014 NW Glisan St.
gers_id: 7f4d2f47-8168-452f-8b69-217d53559846
status: finished
publishable: true
held_reason: null
lon: -122.6927838
lat: 45.5261351
eave_height_m: 16.8
total_height_m: 16.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000041
  review: pipeline/manual-review/91000041-REVIEW.md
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
source_script: pipeline/manual/91000041.py
model_file: models/oregon/multnomah/models-by-gers/7f4d2f47-8168-452f-8b69-217d53559846.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000041 — Biltmore Apartments

2014 NW Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7f4d2f47-8168-452f-8b69-217d53559846`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000041.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Medallions/brackets simplified to belt/cornice bands; sash muntins not modelled; rear court simplified to south facade rhythm
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
