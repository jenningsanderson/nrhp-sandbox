---
nrhp_ref: '92000064'
nrhp_refs_all:
- '92000064'
name: Bexell, John, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 3009 NW. Van Buren Ave.
gers_id: 40905229-df32-43c3-80bb-3e9f4f47f07e
status: finished
publishable: true
held_reason: null
lon: -123.2849495
lat: 44.5709195
eave_height_m: 3.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000064
  review: pipeline/manual-review/92000064-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92000064.py
model_file: models/oregon/benton/models-by-gers/40905229-df32-43c3-80bb-3e9f4f47f07e.gltf
index: models/oregon/benton/index.yaml
---

# 92000064 — Bexell, John, House

3009 NW. Van Buren Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `40905229-df32-43c3-80bb-3e9f4f47f07e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000064.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Catslide eave curve not modelled; dormer system simplified
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
