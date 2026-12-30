---
nrhp_ref: '96001049'
nrhp_refs_all:
- '96001049'
name: Bank of Woodburn
state: oregon
county: Marion
county_slug: marion
city: Woodburn
address: 199 N. Front St.
gers_id: 76ffbb97-e8cf-44a4-95c7-f1f19c68d74d
status: finished
publishable: true
held_reason: null
lon: -122.857735
lat: 45.141750200000004
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001049
  review: pipeline/manual-review/96001049-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001049.py
model_file: models/oregon/marion/models-by-gers/76ffbb97-e8cf-44a4-95c7-f1f19c68d74d.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.857735
  lat: 45.141750200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000626a4b1de4b65ec095d4096822924640cd3ae3fbe2b65ec03b55be6724924640f56569a7e6b65ec098c11891289246408995d1c8e7b65ec0f240649126924640626a4b1de4b65ec095d4096822924640
  bbox:
  - -122.857897
  - 45.141675
  - -122.857604
  - 45.141863
  index_anchor_offset_m: 2.41
---

# 96001049 — Bank of Woodburn

199 N. Front St., Woodburn, Marion County, Oregon.

Status **finished**. GERS `76ffbb97-e8cf-44a4-95c7-f1f19c68d74d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001049.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
