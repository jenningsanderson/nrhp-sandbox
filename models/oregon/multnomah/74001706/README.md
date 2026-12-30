---
nrhp_ref: '74001706'
nrhp_refs_all:
- '74001706'
name: Bishop's House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 219-223 SW Stark St.
gers_id: a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a
status: finished
publishable: true
held_reason: null
lon: -122.67393306
lat: 45.52029538
eave_height_m: 13.5
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001706
  review: pipeline/manual-review/74001706-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001706.py
model_file: models/oregon/multnomah/models-by-gers/a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67393306
  lat: 45.52029538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f4d9a61d23ab5ec07d8c5eb296c24640722fd57121ab5ec0847de0cf95c24640fc77d89f1fab5ec06ee0698d9cc246407e22aa4b21ab5ec068efe76f9dc24640f4d9a61d23ab5ec07d8c5eb296c24640
  bbox:
  - -122.6740183
  - 45.5201969
  - -122.6738052
  - 45.5204296
  index_anchor_offset_m: 2.58
---

# 74001706 — Bishop's House

219-223 SW Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001706.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
