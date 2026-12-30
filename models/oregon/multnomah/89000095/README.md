---
nrhp_ref: '89000095'
nrhp_refs_all:
- '89000095'
name: Dupont, Edward D., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3326 SE Main
gers_id: 6f5e0549-5131-4c35-a0f4-acb56f07c27a
status: finished
publishable: true
held_reason: null
lon: -122.63031228
lat: 45.51339506
eave_height_m: 5.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000095
  review: pipeline/manual-review/89000095-REVIEW.md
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
source_script: pipeline/manual/89000095.py
model_file: models/oregon/multnomah/models-by-gers/6f5e0549-5131-4c35-a0f4-acb56f07c27a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63031228
  lat: 45.51339506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000102accd655a85ec0137b0d66b8c14640202d29d258a85ec090f8156bb8c14640a9cb18d558a85ec05690b0b9b4c1464099c8bbd955a85ec0d912a8b4b4c14640102accd655a85ec0137b0d66b8c14640
  bbox:
  - -122.6304219
  - 45.5133272
  - -122.6302392
  - 45.5134405
  index_anchor_offset_m: 1.89
---

# 89000095 — Dupont, Edward D., House

3326 SE Main, Portland, Multnomah County, Oregon.

Status **finished**. GERS `6f5e0549-5131-4c35-a0f4-acb56f07c27a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000095.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
