---
nrhp_ref: '77001104'
nrhp_refs_all:
- '77001104'
name: Post and King Saloon
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: N. 2nd and E Sts.
gers_id: f71db2ea-6ec4-4b40-8116-903b4551f3db
status: finished
publishable: true
held_reason: null
lon: -120.345258
lat: 42.1905797
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001104
  review: pipeline/manual-review/77001104-REVIEW.md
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
source_script: pipeline/manual/77001104.py
model_file: models/oregon/lake/models-by-gers/f71db2ea-6ec4-4b40-8116-903b4551f3db.gltf
index: models/oregon/lake/index.yaml
---

# 77001104 — Post and King Saloon

N. 2nd and E Sts., Lakeview, Lake County, Oregon.

Status **finished**. GERS `f71db2ea-6ec4-4b40-8116-903b4551f3db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001104.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
