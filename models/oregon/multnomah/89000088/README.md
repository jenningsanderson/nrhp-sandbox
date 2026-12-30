---
nrhp_ref: '89000088'
nrhp_refs_all:
- '89000088'
name: International Harvester Company Warehouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 79 SE Taylor
gers_id: 1c709601-a7cd-4434-947d-d9eca3eaed7c
status: finished
publishable: true
held_reason: null
lon: -122.66510043999999
lat: 45.51535482
eave_height_m: 17.2
total_height_m: 18.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000088
  review: pipeline/manual-review/89000088-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000088.py
model_file: models/oregon/multnomah/models-by-gers/1c709601-a7cd-4434-947d-d9eca3eaed7c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66510043999999
  lat: 45.51535482
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cfeb996f8eaa5ec0626298b8fac14640781a7ad594aa5ec0c79dd2c1fac146401f1730dc94aa5ec0ef9705c9f1c1464076e84f768eaa5ec08a5ccbbff1c14640cfeb996f8eaa5ec0626298b8fac14640
  bbox:
  - -122.6653357
  - 45.5151901
  - -122.6649436
  - 45.515465
  index_anchor_offset_m: 4.3
---

# 89000088 — International Harvester Company Warehouse

79 SE Taylor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `1c709601-a7cd-4434-947d-d9eca3eaed7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000088.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
