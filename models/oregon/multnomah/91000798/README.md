---
nrhp_ref: '91000798'
nrhp_refs_all:
- '91000798'
name: Smith, Blaine, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5219 SE. Belmont St.
gers_id: 7e668831-b2d8-447d-8d76-f363c1e1da57
status: finished
publishable: true
held_reason: null
lon: -122.6092095
lat: 45.51684566111111
eave_height_m: 6.3
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000798
  review: pipeline/manual-review/91000798-REVIEW.md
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
source_script: pipeline/manual/91000798.py
model_file: models/oregon/multnomah/models-by-gers/7e668831-b2d8-447d-8d76-f363c1e1da57.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6092095
  lat: 45.51684566111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000012000000fc3acb87fba65ec03843160e29c24640ae523019fda65ec068f5c42929c246408ad8710dfda65ec0fc9af6de29c2464043e158bcfda65ec03e5c72dc29c246406cd33318fea65ec074b7eba529c24640dd747055fea65ec0b5ee303729c246403073cb58fea65ec0b5c01e1329c246405a09826cfea65ec0b5c01e1329c246402569ed6cfea65ec08cb73aa528c2464018737c59ffa65ec0b079b02028c246407792be5affa65ec0bde5eac726c246400d271f71fea65ec0fea666c526c24640ad07dd6ffea65ec011bc6b1a25c24640e496a0d0fca65ec011bc6b1a25c24640a31ddc42fca65ec0ed6fbf3225c2464027c0b0fcf9a65ec005b28d2e25c24640d3c155f9f9a65ec07a04920b29c24640fc3acb87fba65ec03843160e29c24640
  bbox:
  - -122.6093356
  - 45.5167573
  - -122.6090072
  - 45.5169028
  index_anchor_offset_m: 3.49
---

# 91000798 — Smith, Blaine, House

5219 SE. Belmont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7e668831-b2d8-447d-8d76-f363c1e1da57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000798.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
