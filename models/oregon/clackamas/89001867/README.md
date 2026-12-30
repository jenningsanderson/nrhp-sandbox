---
nrhp_ref: '89001867'
nrhp_refs_all:
- '89001867'
name: Shindler, William, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Milwaukie
address: 3235 SE. Harrison St.
gers_id: 6832b773-71d6-4c70-a518-ffddada4cc6b
status: finished
publishable: true
held_reason: null
lon: -122.62888230000001
lat: 45.4468927
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001867
  review: pipeline/manual-review/89001867-REVIEW.md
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
source_script: pipeline/manual/89001867.py
model_file: models/oregon/clackamas/models-by-gers/6832b773-71d6-4c70-a518-ffddada4cc6b.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.62888230000001
  lat: 45.4468927
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000bb89100d41a85ec0325b0de434b94640af68290f41a85ec0d4ba682332b946409f967a713da85ec0c37d891d32b94640e157f66e3da85ec08c5e57dd34b94640bb89100d41a85ec0325b0de434b94640
  bbox:
  - -122.6289709
  - 45.4468419
  - -122.6287496
  - 45.4469266
  index_anchor_offset_m: 1.96
---

# 89001867 — Shindler, William, House

3235 SE. Harrison St., Milwaukie, Clackamas County, Oregon.

Status **finished**. GERS `6832b773-71d6-4c70-a518-ffddada4cc6b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001867.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
