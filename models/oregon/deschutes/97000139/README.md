---
nrhp_ref: '97000139'
nrhp_refs_all:
- '97000139'
name: Odem, Milton, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Redmond
address: 623 S. W. 12th St.
gers_id: 9128fbaa-6199-449f-86f6-a3f55d9eecc4
status: finished
publishable: true
held_reason: null
lon: -121.1809777
lat: 44.27114824
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000139
  review: pipeline/manual-review/97000139-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000139.py
model_file: models/oregon/deschutes/models-by-gers/9128fbaa-6199-449f-86f6-a3f55d9eecc4.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.1809777
  lat: 44.27114824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000061f25025944b5ec05b615518b62246405a12a0a6964b5ec038e7960cb622464048d5c0a0964b5ec08143a852b32246404fb5711f944b5ec00ffe8f5db322464061f25025944b5ec05b615518b6224640
  bbox:
  - -121.18107
  - 44.2710975
  - -121.1809157
  - 44.2711821
  index_anchor_offset_m: 1.52
---

# 97000139 — Odem, Milton, House

623 S. W. 12th St., Redmond, Deschutes County, Oregon.

Status **finished**. GERS `9128fbaa-6199-449f-86f6-a3f55d9eecc4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000139.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
