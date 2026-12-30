---
nrhp_ref: '89000093'
nrhp_refs_all:
- '89000093'
name: Farrer, Franklin W., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2706 SE Yamhill
gers_id: 26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8
status: finished
publishable: true
held_reason: null
lon: -122.6379132
lat: 45.51552014
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000093
  review: pipeline/manual-review/89000093-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000093.py
model_file: models/oregon/multnomah/models-by-gers/26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6379132
  lat: 45.51552014
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006a786979d4a85ec03c66a032fec14640bd76c47cd4a85ec027eec220fac1464041199936d2a85ec0d3ef671dfac14640ee1a3e33d2a85ec054a86e2efec146406a786979d4a85ec03c66a032fec14640
  bbox:
  - -122.6379692
  - 45.5154454
  - -122.6378296
  - 45.51557
  index_anchor_offset_m: 1.75
---

# 89000093 — Farrer, Franklin W., House

2706 SE Yamhill, Portland, Multnomah County, Oregon.

Status **finished**. GERS `26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000093.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
