---
nrhp_ref: '100007861'
nrhp_refs_all:
- '100007861'
name: Phoenix Pharmacy
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6615 SE Foster Rd.
gers_id: 7587593e-d366-4e64-b0a5-fc4964ddde3a
status: finished
publishable: true
held_reason: null
lon: -122.59452743333333
lat: 45.48893555
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007861
  review: pipeline/manual-review/100007861-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007861.py
model_file: models/oregon/multnomah/models-by-gers/7587593e-d366-4e64-b0a5-fc4964ddde3a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59452743333333
  lat: 45.48893555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000046f185240ea65ec07da0cb8a97be46409ff4cf1d0ea65ec0c09bc99294be46409b3dd00a0ca65ec09dcb1eb292be4640eee2a2ff0aa65ec0734c71b092be4640062571fb0aa65ec05f590e9997be464046f185240ea65ec07da0cb8a97be4640
  bbox:
  - -122.5946132
  - 45.4888516
  - -122.5944203
  - 45.4890014
  index_anchor_offset_m: 2.25
---

# 100007861 — Phoenix Pharmacy

6615 SE Foster Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7587593e-d366-4e64-b0a5-fc4964ddde3a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007861.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
