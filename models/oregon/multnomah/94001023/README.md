---
nrhp_ref: '94001023'
nrhp_refs_all:
- '94001023'
name: Eugene Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2030 NW Flanders St.
gers_id: b85f8f75-e734-4dbf-9969-618c0a74da98
status: finished
publishable: true
held_reason: null
lon: -122.6930708888889
lat: 45.525446755555556
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001023
  review: pipeline/manual-review/94001023-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94001023.py
model_file: models/oregon/multnomah/models-by-gers/b85f8f75-e734-4dbf-9969-618c0a74da98.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6930708888889
  lat: 45.525446755555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000024e18cab5bac5ec0186c34ca44c34640ee6536235eac5ec08fb63bb544c3464017b7d1005eac5ec0b72000dd3cc34640a913d04458ac5ec07088a70d3dc346407fc2346758ac5ec05a5bc2eb44c34640d701c6e95aac5ec0d1a5c9d644c34640c6adddd15aac5ec06e68ca4e3fc34640482d39935bac5ec0c86b14483fc3464024e18cab5bac5ec0186c34ca44c34640
  bbox:
  - -122.6932457
  - 45.5252949
  - -122.6928875
  - 45.5255408
  index_anchor_offset_m: 7.94
---

# 94001023 — Eugene Apartments

2030 NW Flanders St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b85f8f75-e734-4dbf-9969-618c0a74da98`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001023.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
