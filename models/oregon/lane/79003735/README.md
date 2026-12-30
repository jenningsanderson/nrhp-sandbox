---
nrhp_ref: '79003735'
nrhp_refs_all:
- '79003735'
name: Schaefers Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1001 Willamette St.
gers_id: 70a80fe8-a538-48bf-846b-633ef57e15a0
status: finished
publishable: true
held_reason: null
lon: -123.09241803333333
lat: 44.04864325
eave_height_m: 8.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003735
  review: pipeline/manual-review/79003735-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/79003735.py
model_file: models/oregon/lane/models-by-gers/70a80fe8-a538-48bf-846b-633ef57e15a0.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09241803333333
  lat: 44.04864325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b0726891edc55ec0b2d991ea3b064640aa567089edc55ec0f07fec9a350646400393c08be3c55ec0df420d95350646405cad1397e3c55ec088e41a553c064640e09ae040edc55ec0b768b74c3c064640b0726891edc55ec0b2d991ea3b064640
  bbox:
  - -123.092625
  - 44.0485102
  - -123.0920133
  - 44.0487162
  index_anchor_offset_m: 8.85
---

# 79003735 — Schaefers Building

1001 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `70a80fe8-a538-48bf-846b-633ef57e15a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003735.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
