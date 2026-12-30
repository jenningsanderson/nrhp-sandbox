---
nrhp_ref: '80003309'
nrhp_refs_all:
- '80003309'
name: Central Building
state: oregon
county: Curry
county_slug: curry
city: Brookings
address: 703 Chetco Ave.
gers_id: fb45aa36-f730-41f4-b483-58484d9c31c2
status: finished
publishable: true
held_reason: null
lon: -124.28331114444444
lat: 42.05196632222222
eave_height_m: 5.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003309
  review: pipeline/manual-review/80003309-REVIEW.md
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
source_script: pipeline/manual/80003309.py
model_file: models/oregon/curry/models-by-gers/fb45aa36-f730-41f4-b483-58484d9c31c2.gltf
index: models/oregon/curry/index.yaml
anchor:
  lon: -124.28331114444444
  lat: 42.05196632222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007787140324125fc0f7562426a8064540b2b6ce6424125fc05f2e3df5a3064540dea6e4411f125fc0d031d6eda20645406dd795e01e125fc0695abd1ea7064540e3eab6fa20125fc069e4f38aa7064540136f53f220125fc0c87663e6a7064540bf6d5cb521125fc086e3f90ca80645408fe9bfbd21125fc027518ab1a70645407787140324125fc0f7562426a8064540
  bbox:
  - -124.2834713
  - 42.0518472
  - -124.2831346
  - 42.0520065
  index_anchor_offset_m: 4.41
---

# 80003309 — Central Building

703 Chetco Ave., Brookings, Curry County, Oregon.

Status **finished**. GERS `fb45aa36-f730-41f4-b483-58484d9c31c2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003309.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
