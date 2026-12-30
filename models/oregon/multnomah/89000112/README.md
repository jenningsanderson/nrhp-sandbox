---
nrhp_ref: '89000112'
nrhp_refs_all:
- '89000112'
name: Parelius, Martin, Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 423--29 and 433--39 SE 28th
gers_id: a756bcba-fdce-4964-b691-944df9aed1cc
status: finished
publishable: true
held_reason: null
lon: -122.6375231
lat: 45.51945248
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000112
  review: pipeline/manual-review/89000112-REVIEW.md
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
source_script: pipeline/manual/89000112.py
model_file: models/oregon/multnomah/models-by-gers/a756bcba-fdce-4964-b691-944df9aed1cc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6375231
  lat: 45.51945248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000098cf50dcca85ec0625ffc7e7bc246409213dcfecba85ec01282fa3b80c24640134548ddcea85ec04739984d80c246408abd61eccea85ec097169a907bc24640098cf50dcca85ec0625ffc7e7bc24640
  bbox:
  - -122.6376296
  - 45.5193938
  - -122.6374509
  - 45.5195405
  index_anchor_offset_m: 2.1
---

# 89000112 — Parelius, Martin, Fourplex

423--29 and 433--39 SE 28th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a756bcba-fdce-4964-b691-944df9aed1cc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000112.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
