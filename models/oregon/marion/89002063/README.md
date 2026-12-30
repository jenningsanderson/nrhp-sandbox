---
nrhp_ref: '89002063'
nrhp_refs_all:
- '89002063'
name: Collins, George, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1340 Chemeketa St. NE.
gers_id: f560d228-4015-4834-9cd9-009ce6bf6fc2
status: finished
publishable: true
held_reason: null
lon: -123.02421042857144
lat: 44.93846871428571
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002063
  review: pipeline/manual-review/89002063-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89002063.py
model_file: models/oregon/marion/models-by-gers/f560d228-4015-4834-9cd9-009ce6bf6fc2.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.02421042857144
  lat: 44.93846871428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000b2be81c98dc15ec068ec4b361e78464017b83cd68cc15ec0749a05da1d7846404d13b69f8cc15ec061fbc9181f7846408388d4b48bc15ec03e25e7c41e7846406b60ab048bc15ec0e82e89b322784640d0f1d1e28cc15ec02fdb4e5b23784640b2be81c98dc15ec068ec4b361e784640
  bbox:
  - -123.024279
  - 44.938411
  - -123.02411
  - 44.938579
  index_anchor_offset_m: 4.23
---

# 89002063 — Collins, George, House

1340 Chemeketa St. NE., Salem, Marion County, Oregon.

Status **finished**. GERS `f560d228-4015-4834-9cd9-009ce6bf6fc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89002063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
