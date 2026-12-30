---
nrhp_ref: '90001511'
nrhp_refs_all:
- '90001511'
name: Nicolai, Harry T., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2621 NW Westover Rd.
gers_id: 046cd196-6b3c-4975-bd09-151a6d9c2f06
status: finished
publishable: true
held_reason: null
lon: -122.70561305555556
lat: 45.528512988888885
eave_height_m: 6.4
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001511
  review: pipeline/manual-review/90001511-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001511.py
model_file: models/oregon/multnomah/models-by-gers/046cd196-6b3c-4975-bd09-151a6d9c2f06.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70561305555556
  lat: 45.528512988888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000006e0e21f829ad5ec070c74043a4c34640ecab06bc27ad5ec023fce659a4c346401b47acc527ad5ec099caec3da6c34640fe8cc17927ad5ec058097140a6c346402d28678327ad5ec0b5334c6da9c34640bb0a293f29ad5ec0153c855ca9c3464056cfee3529ad5ec034bdc458a6c34640202cbefc29ad5ec0f8003851a6c346406e0e21f829ad5ec070c74043a4c34640
  bbox:
  - -122.7056877
  - 45.5284504
  - -122.7055344
  - 45.528608
  index_anchor_offset_m: 5.54
---

# 90001511 — Nicolai, Harry T., House

2621 NW Westover Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `046cd196-6b3c-4975-bd09-151a6d9c2f06`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001511.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
