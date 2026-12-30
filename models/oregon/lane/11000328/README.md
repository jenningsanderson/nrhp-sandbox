---
nrhp_ref: '11000328'
nrhp_refs_all:
- '11000328'
name: Springfield Motors Buick Dealership
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 702 N. A St.
gers_id: 40918ee7-1529-48aa-8bbe-25c1c409b3d1
status: finished
publishable: true
held_reason: null
lon: -123.01653936
lat: 44.04725476
eave_height_m: 4.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000328
  review: pipeline/manual-review/11000328-REVIEW.md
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
source_script: pipeline/manual/11000328.py
model_file: models/oregon/lane/models-by-gers/40918ee7-1529-48aa-8bbe-25c1c409b3d1.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.01653936
  lat: 44.04725476
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a0000009566f3380cc15ec0fd602a4712064640aac7c73810c15ec0df196d551206464069064c3b10c15ec0f78f85e8100646402140e14710c15ec0906d7429090646407527333910c15ec0840772f5080646402112cf2310c15ec037e0f3c308064640a47dbd0c10c15ec0736e6ea708064640ec2c1fee0fc15ec07f784c93080646406bfe4e490cc15ec0c63eb786080646409566f3380cc15ec0fd602a4712064640
  bbox:
  - -123.0166187
  - 44.0471352
  - -123.016371
  - 44.0474345
  index_anchor_offset_m: 4.06
---

# 11000328 — Springfield Motors Buick Dealership

702 N. A St., Springfield, Lane County, Oregon.

Status **finished**. GERS `40918ee7-1529-48aa-8bbe-25c1c409b3d1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000328.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
