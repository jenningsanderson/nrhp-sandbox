---
nrhp_ref: '99001713'
nrhp_refs_all:
- '99001713'
name: Butler Bank
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 301 Oak Ave.
gers_id: 495c2ab9-a0f8-42c8-9989-bc9777235529
status: finished
publishable: true
held_reason: null
lon: -121.51354810000001
lat: 45.70863832
eave_height_m: 8.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001713.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001713.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001713
  review: pipeline/manual-review/99001713-REVIEW.md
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
source_script: pipeline/manual/99001713.py
model_file: models/oregon/hood_river/models-by-gers/495c2ab9-a0f8-42c8-9989-bc9777235529.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51354810000001
  lat: 45.70863832
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000e80423e5dd605ec006859c52b9da464034547bc7df605ec030044a54b9da4640283394c9df605ec046bb65e2b1da46404c9649c3df605ec0e10f9ab8b0da46407d6b71d7dc605ec0b790ecb6b0da4640832b4597dc605ec0c9cdcbbcb0da4640b9cbd996dc605ec0abdcfa9fb2da4640ee51c94add605ec0abdcfa9fb2da46408f328749dd605ec006859c52b9da4640e80423e5dd605ec006859c52b9da4640
  bbox:
  - -121.5136589
  - 45.7085179
  - -121.5134637
  - 45.7087808
  index_anchor_offset_m: 5.17
---

# 99001713 — Butler Bank

301 Oak Ave., Hood River, Hood River County, Oregon.

Status **finished**. GERS `495c2ab9-a0f8-42c8-9989-bc9777235529`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99001713.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
