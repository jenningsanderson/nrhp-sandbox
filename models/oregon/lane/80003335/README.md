---
nrhp_ref: '80003335'
nrhp_refs_all:
- '80003335'
name: Hayse Blacksmith Shop
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 357 Van Buren St.
gers_id: fecd738e-f8bc-4fbe-8400-2fad94ec3171
status: finished
publishable: true
held_reason: null
lon: -123.1091995
lat: 44.055913200000006
eave_height_m: 3.5
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003335
  review: pipeline/manual-review/80003335-REVIEW.md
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
source_script: pipeline/manual/80003335.py
model_file: models/oregon/lane/models-by-gers/fecd738e-f8bc-4fbe-8400-2fad94ec3171.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.1091995
  lat: 44.055913200000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000cd8bb8a5fac65ec05023884e2a074640e8757a9400c75ec097e9f2412a0746405fd78a9100c75ec0518b1c7d270746408a4b9f67fdc65ec0f887d28327074640966c8665fdc65ec082b9cc9f25074640500eb0a0fac65ec093f6aba525074640cd8bb8a5fac65ec05023884e2a074640
  bbox:
  - -123.1094104
  - 44.0558357
  - -123.1090471
  - 44.0559786
  index_anchor_offset_m: 3.4
---

# 80003335 — Hayse Blacksmith Shop

357 Van Buren St., Eugene, Lane County, Oregon.

Status **finished**. GERS `fecd738e-f8bc-4fbe-8400-2fad94ec3171`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003335.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
