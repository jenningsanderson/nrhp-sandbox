---
nrhp_ref: '79002059'
nrhp_refs_all:
- '79002059'
name: U.S. Post Office
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 704 SE Cass Ave.
gers_id: 3efbdfd9-84da-421f-bc2f-d59bec1c5c16
status: finished
publishable: true
held_reason: null
lon: -123.34631902000001
lat: 43.20871488
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002059
  review: pipeline/manual-review/79002059-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002059.py
model_file: models/oregon/douglas/models-by-gers/3efbdfd9-84da-421f-bc2f-d59bec1c5c16.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34631902000001
  lat: 43.20871488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000025e021d62cd65ec097a7188cb69a45405d363ae727d65ec0818b5fc2b29a4540220db8f825d65ec02b61b719b89a4540b4160be82ad65ec0d53c47e4bb9a454025e021d62cd65ec097a7188cb69a4540
  bbox:
  - -123.3464866
  - 43.2085803
  - -123.3460676
  - 43.208859
  index_anchor_offset_m: 3.44
---

# 79002059 — U.S. Post Office

704 SE Cass Ave., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `3efbdfd9-84da-421f-bc2f-d59bec1c5c16`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002059.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
