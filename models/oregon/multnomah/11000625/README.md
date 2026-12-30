---
nrhp_ref: '11000625'
nrhp_refs_all:
- '11000625'
name: Powers, Ira F., Warehouse and Factory
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 123 NE. 3rd Ave.
gers_id: 850a84b5-dd8f-407e-8453-d18b1f106f05
status: finished
publishable: true
held_reason: null
lon: -122.6630074
lat: 45.52406188
eave_height_m: 12.6
total_height_m: 18.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000625
  review: pipeline/manual-review/11000625-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/11000625.py
model_file: models/oregon/multnomah/models-by-gers/850a84b5-dd8f-407e-8453-d18b1f106f05.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6630074
  lat: 45.52406188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000466689296caa5ec06fb5f3a21bc34640c5feb27b72aa5ec0577325a71bc346407833599272aa5ec02bea82b009c346402203d42f6caa5ec0016bd5ae09c34640466689296caa5ec06fb5f3a21bc34640
  bbox:
  - -122.6632429
  - 45.523733
  - -122.6628517
  - 45.5242814
  index_anchor_offset_m: 6.77
---

# 11000625 — Powers, Ira F., Warehouse and Factory

123 NE. 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `850a84b5-dd8f-407e-8453-d18b1f106f05`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000625.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
