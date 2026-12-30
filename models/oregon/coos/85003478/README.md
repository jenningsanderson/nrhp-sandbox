---
nrhp_ref: '85003478'
nrhp_refs_all:
- '85003478'
name: Myrtle Arms Apartment Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: Sixth and Central Sts.
gers_id: aa98abd9-ec7f-45f4-beff-7d6b795eadb1
status: finished
publishable: true
held_reason: null
lon: -124.21821580000001
lat: 43.36775342
eave_height_m: 10.8
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003478.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003478.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003478
  review: pipeline/manual-review/85003478-REVIEW.md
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
source_script: pipeline/manual/85003478.py
model_file: models/oregon/coos/models-by-gers/aa98abd9-ec7f-45f4-beff-7d6b795eadb1.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21821580000001
  lat: 43.36775342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004d1b6904f60d5fc0ef02250516af4540879d7301f90d5fc0fb3a151516af45406f72ae17f90d5fc017597c540daf4540ff4f0f1bf60d5fc00b218c440daf45404d1b6904f60d5fc0ef02250516af4540
  bbox:
  - -124.2183284
  - 43.3675924
  - -124.2181407
  - 43.3678614
  index_anchor_offset_m: 3.3
---

# 85003478 — Myrtle Arms Apartment Building

Sixth and Central Sts., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `aa98abd9-ec7f-45f4-beff-7d6b795eadb1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003478.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
