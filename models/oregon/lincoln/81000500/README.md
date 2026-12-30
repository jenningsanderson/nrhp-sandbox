---
nrhp_ref: '81000500'
nrhp_refs_all:
- '81000500'
name: Roper, Charles and Theresa, House
state: oregon
county: Lincoln
county_slug: lincoln
city: Newport
address: 620 SW Alder St.
gers_id: 36da845c-40d9-403b-ade1-ba390c7ff8ae
status: finished
publishable: true
held_reason: null
lon: -124.05897128571428
lat: 44.63330157142857
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000500
  review: pipeline/manual-review/81000500-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000500.py
model_file: models/oregon/lincoln/models-by-gers/36da845c-40d9-403b-ade1-ba390c7ff8ae.gltf
index: models/oregon/lincoln/index.yaml
anchor:
  lon: -124.05897128571428
  lat: 44.63330157142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000006b0bcf4bc5035fc022a5d93c0e5146403dbb7cebc3035fc010069e7b0f514640959ee925c6035fc0f60d4c6e14514640bde3141dc9035fc038656ebe11514640946a9f8ec7035fc0c39ca04d0e5146409b75c6f7c5035fc093e4b9be0f5146406b0bcf4bc5035fc022a5d93c0e514640
  bbox:
  - -124.05915
  - 44.633247
  - -124.058833
  - 44.633436
  index_anchor_offset_m: 3.07
---

# 81000500 — Roper, Charles and Theresa, House

620 SW Alder St., Newport, Lincoln County, Oregon.

Status **finished**. GERS `36da845c-40d9-403b-ade1-ba390c7ff8ae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000500.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
