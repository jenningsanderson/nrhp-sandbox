---
nrhp_ref: 01000932
nrhp_refs_all:
- 01000932
name: Hughes, Dr. Herbert H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 1229 W. Powell Blvd.
gers_id: 762e3fd9-7a41-4e4d-87bd-0aa57171cc0b
status: finished
publishable: true
held_reason: null
lon: -122.44452752
lat: 45.49738422
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000932.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000932.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000932
  review: pipeline/manual-review/01000932-REVIEW.md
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
source_script: pipeline/manual/01000932.py
model_file: models/oregon/multnomah/models-by-gers/762e3fd9-7a41-4e4d-87bd-0aa57171cc0b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.44452752
  lat: 45.49738422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a256e24b729c5ec0c7b8e2e2a8bf4640ba98b047729c5ec0377cc15dacbf4640ad29da66749c5ec0b4f9c962acbf46405f47776b749c5ec04436ebe7a8bf4640a256e24b729c5ec0c7b8e2e2a8bf4640
  bbox:
  - -122.4446057
  - 45.4973415
  - -122.4444751
  - 45.4974483
  index_anchor_offset_m: 1.55
---

# 01000932 — Hughes, Dr. Herbert H., House

1229 W. Powell Blvd., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `762e3fd9-7a41-4e4d-87bd-0aa57171cc0b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000932.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
