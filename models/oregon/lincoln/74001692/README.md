---
nrhp_ref: '74001692'
nrhp_refs_all:
- '74001692'
name: Old Yaquina Bay Lighthouse
state: oregon
county: Lincoln
county_slug: lincoln
city: Newport
address: Yaquina Bay State Park
gers_id: 57f28943-a166-42ab-ba36-d3107cd9ee32
status: finished
publishable: true
held_reason: null
lon: -124.06298417142857
lat: 44.62417995714286
eave_height_m: 6.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001692
  review: pipeline/manual-review/74001692-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001692.py
model_file: models/oregon/lincoln/models-by-gers/57f28943-a166-42ab-ba36-d3107cd9ee32.gltf
index: models/oregon/lincoln/index.yaml
anchor:
  lon: -124.06298417142857
  lat: 44.62417995714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002c9496db07045fc0efa2f9ade74f4640d7755e190a045fc02680acf1e34f4640f6381d1208045fc0f2bad97ae14f4640977b37cc06045fc0afab6e9ae34f4640e4cd2be807045fc0a33f34f3e44f464097a949f006045fc04331c390e64f46402c9496db07045fc0efa2f9ade74f4640
  bbox:
  - -124.0631164
  - 44.6240686
  - -124.0629149
  - 44.6242578
  index_anchor_offset_m: 4.14
---

# 74001692 — Old Yaquina Bay Lighthouse

Yaquina Bay State Park, Newport, Lincoln County, Oregon.

Status **finished**. GERS `57f28943-a166-42ab-ba36-d3107cd9ee32`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001692.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
