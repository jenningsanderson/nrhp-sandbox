---
nrhp_ref: '13000982'
nrhp_refs_all:
- '13000982'
name: Rinehart Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3037-3041 N. Williams Ave.
gers_id: 610e85f1-10ee-4251-970d-d82313955d0c
status: finished
publishable: true
held_reason: null
lon: -122.6669168
lat: 45.5451842
eave_height_m: 7.6
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000982.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000982.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000982
  review: pipeline/manual-review/13000982-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/13000982.py
model_file: models/oregon/multnomah/models-by-gers/610e85f1-10ee-4251-970d-d82313955d0c.gltf
index: models/oregon/multnomah/index.yaml
---

# 13000982 — Rinehart Building

3037-3041 N. Williams Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `610e85f1-10ee-4251-970d-d82313955d0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000982.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF 1-page placeholder; embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
