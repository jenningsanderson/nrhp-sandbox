---
nrhp_ref: '87000385'
nrhp_refs_all:
- '87000385'
name: Mabee--Mayberry House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 309 Seventh St.
gers_id: fc4e6801-8ed0-47d2-9849-fc96dfdb8144
status: finished
publishable: true
held_reason: null
lon: -123.08239
lat: 45.218488
eave_height_m: 4.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000385
  review: pipeline/manual-review/87000385-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000385.py
model_file: models/oregon/yamhill/models-by-gers/fc4e6801-8ed0-47d2-9849-fc96dfdb8144.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08239
  lat: 45.218488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000dcbddc2747c55ec0ff7a8505f79b4640ca6c904946c55ec0ee43de72f59b46400116f9f543c55ec069fd2d01f89b4640126745d444c55ec07a34d593f99b4640dcbddc2747c55ec0ff7a8505f79b4640
  bbox:
  - -123.082468
  - 45.218428
  - -123.082273
  - 45.218554
  index_anchor_offset_m: 1.56
---

# 87000385 — Mabee--Mayberry House

309 Seventh St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `fc4e6801-8ed0-47d2-9849-fc96dfdb8144`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000385.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
