---
nrhp_ref: '90001510'
nrhp_refs_all:
- '90001510'
name: St. John's Episcopal Church
state: oregon
county: Lincoln
county_slug: lincoln
city: Toledo
address: 110 NE Alder St.
gers_id: 81c97ad8-2258-4858-827e-f8bd4785bf14
status: finished
publishable: true
held_reason: null
lon: -123.9356755
lat: 44.6206675
eave_height_m: 5.3
total_height_m: 13.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001510
  review: pipeline/manual-review/90001510-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''note'': ''main church = south strip 18.3x7.9m + east portico bump; north lobe
    12.7x6.2m modelled as 1948 addition, possible rectory merge simplified''}'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001510.py
model_file: models/oregon/lincoln/models-by-gers/81c97ad8-2258-4858-827e-f8bd4785bf14.gltf
index: models/oregon/lincoln/index.yaml
---

# 90001510 — St. John's Episcopal Church

110 NE Alder St., Toledo, Lincoln County, Oregon.

Status **finished**. GERS `81c97ad8-2258-4858-827e-f8bd4785bf14`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001510.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'note': 'main church = south strip 18.3x7.9m + east portico bump; north lobe 12.7x6.2m modelled as 1948 addition, possible rectory merge simplified'}

## Gaps

- North footprint lobe modelled as the described 1948 one-story addition; if it also merges the rectory/link, that portion is simplified to the addition form - main church strip + east portico bump in footprint are unambiguous
- Steeple height from photo proportions; Overture heightM 4.81 is below eave and not used
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)
