---
nrhp_ref: '90000278'
nrhp_refs_all:
- '90000278'
name: Wells--Guthrie House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6651 SE. Scott Dr.
gers_id: e0d29282-aa20-4239-b5b6-36cf61e59051
status: finished
publishable: true
held_reason: null
lon: -122.59492651428572
lat: 45.51823918571428
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000278
  review: pipeline/manual-review/90000278-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000278.py
model_file: models/oregon/multnomah/models-by-gers/e0d29282-aa20-4239-b5b6-36cf61e59051.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59492651428572
  lat: 45.51823918571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000cd6960f511a65ec0ff5481ff52c24640bb2c81ef11a65ec02cadd05158c246408b46883c13a65ec07fab2b5558c2464008c4904113a65ec08c1766fc56c24640b4603d4915a65ec039190bf956c24640d1be034d15a65ec0a651370653c24640cd6960f511a65ec0ff5481ff52c24640
  bbox:
  - -122.5950501
  - 45.5181579
  - -122.5948447
  - 45.5183207
  index_anchor_offset_m: 2.77
---

# 90000278 — Wells--Guthrie House

6651 SE. Scott Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e0d29282-aa20-4239-b5b6-36cf61e59051`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000278.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
