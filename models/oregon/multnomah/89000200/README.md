---
nrhp_ref: '89000200'
nrhp_refs_all:
- '89000200'
name: Flatiron Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1223--1225 SW Stark St.
gers_id: 9573005e-1515-400d-ade1-6cd774181d58
status: finished
publishable: true
held_reason: null
lon: -122.68372536
lat: 45.52283536
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000200
  review: pipeline/manual-review/89000200-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000200.py
model_file: models/oregon/multnomah/models-by-gers/9573005e-1515-400d-ade1-6cd774181d58.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68372536
  lat: 45.52283536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000013286211c3ab5ec081da5ec1ecc24640c029070ec3ab5ec0bdb09014ecc24640e5ac99c6c0ab5ec02f8617e9eac24640dfa7aad0c0ab5ec0330f05d8ecc2464013286211c3ab5ec081da5ec1ecc24640
  bbox:
  - -122.683781
  - 45.5227939
  - -122.6836411
  - 45.5228529
  index_anchor_offset_m: 4.64
---

# 89000200 — Flatiron Building

1223--1225 SW Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9573005e-1515-400d-ade1-6cd774181d58`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000200.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
