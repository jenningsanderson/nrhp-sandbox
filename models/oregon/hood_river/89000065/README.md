---
nrhp_ref: '89000065'
nrhp_refs_all:
- '89000065'
name: Slade, J. E., House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1209 State St.
gers_id: 4858c8af-0dcf-4864-adb1-0a0834ec5877
status: finished
publishable: true
held_reason: null
lon: -121.52377118181818
lat: 45.707689
eave_height_m: 4.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000065
  review: pipeline/manual-review/89000065-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000065.py
model_file: models/oregon/hood_river/models-by-gers/4858c8af-0dcf-4864-adb1-0a0834ec5877.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.52377118181818
  lat: 45.707689
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000009911de1e84615ec0aeba0ed594da46403909a52f84615ec03bdf4f8d97da464015ff774485615ec06b63ec8497da46402d41464085615ec0d619df1797da464079909e2287615ec065a6b4fe96da4640a9143b1a87615ec013807f4a95da464092ec116a86615ec0e3fbe25295da4640d9b27c5d86615ec0de72f56393da46403318231285615ec07f6abc7493da46400394861a85615ec0de3eabcc94da46409911de1e84615ec0aeba0ed594da4640
  bbox:
  - -121.523873
  - 45.707623
  - -121.523689
  - 45.70775
  index_anchor_offset_m: 2.2
---

# 89000065 — Slade, J. E., House

1209 State St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `4858c8af-0dcf-4864-adb1-0a0834ec5877`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 139m2 smaller than stated 45x48ft plan (201m2); modelled on footprint, plan dims may include projections/porches
- Unseen elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
