---
nrhp_ref: 09000706
nrhp_refs_all:
- 09000706
name: Hotel Alma
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 303 SW 12th Avenue
gers_id: 0302989b-4bcc-4f5b-ad4c-d07aa3ee69bc
status: finished
publishable: true
held_reason: null
lon: -122.68342532857143
lat: 45.52279488571428
eave_height_m: 12.35
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000706
  review: pipeline/manual-review/09000706-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/09000706.py
model_file: models/oregon/multnomah/models-by-gers/0302989b-4bcc-4f5b-ad4c-d07aa3ee69bc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68342532857143
  lat: 45.52279488571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000dfa7aad0c0ab5ec0330f05d8ecc24640e5ac99c6c0ab5ec02f8617e9eac246406ba395d6baab5ec0a70aa1dee7c2464053d7906ebaab5ec03c54ae4be8c246400c11267bbaab5ec01d1b26bfeac246402f8be486baab5ec0ce2fef16edc24640dfa7aad0c0ab5ec0330f05d8ecc24640
  bbox:
  - -122.6836435
  - 45.5227011
  - -122.6832539
  - 45.5228604
  index_anchor_offset_m: 6.69
---

# 09000706 — Hotel Alma

303 SW 12th Avenue, Portland, Multnomah County, Oregon.

Status **finished**. GERS `0302989b-4bcc-4f5b-ad4c-d07aa3ee69bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000706.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Storefront infill/restoration eras simplified to original tripartite plate glass; fire escape and rooftop billboard/signage omitted
- Bay-window side lights simplified; window counts from photo rhythm, not surveyed

## Judge / review summary

independentReview: recorded (separate agent)
