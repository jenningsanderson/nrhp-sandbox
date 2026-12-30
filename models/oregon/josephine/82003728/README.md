---
nrhp_ref: '82003728'
nrhp_refs_all:
- '82003728'
name: Clemens, Michael, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 612 NW 3rd St.
gers_id: 774f5a03-c2d7-4f54-bf65-ea4803e282ce
status: finished
publishable: true
held_reason: null
lon: -123.32859124444445
lat: 42.444669222222224
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003728.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003728.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003728
  review: pipeline/manual-review/82003728-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003728.py
model_file: models/oregon/josephine/models-by-gers/774f5a03-c2d7-4f54-bf65-ea4803e282ce.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32859124444445
  lat: 42.444669222222224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000152aee2e06d55ec0a0b7c205ea3845402dcb7cac05d55ec02ec896e5eb3845404e362f9809d55ec0ce9f8037ee38454060144e1c0ad55ec09992f650ec384540cc5aaf8e08d55ec03a483e65eb3845409c60490309d55ec023de95b8e938454056e8cdf206d55ec048bab07fe83845405c63867c06d55ec005210f33ea384540152aee2e06d55ec0a0b7c205ea384540
  bbox:
  - -123.3287421
  - 42.4445953
  - -123.3284713
  - 42.4447698
  index_anchor_offset_m: 1.52
---

# 82003728 — Clemens, Michael, House

612 NW 3rd St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `774f5a03-c2d7-4f54-bf65-ea4803e282ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003728.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
