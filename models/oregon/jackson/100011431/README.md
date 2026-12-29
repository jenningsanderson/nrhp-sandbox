---
nrhp_ref: '100011431'
nrhp_refs_all:
- '100011431'
name: Lee-Janouch House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 1202 East Main Street
gers_id: 1b508897-324d-465c-9c75-9eb80ce686d8
status: finished
publishable: true
held_reason: null
lon: -122.8588416
lat: 42.3276634
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011431.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011431.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011431
  review: pipeline/manual-review/100011431-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100011431.py
model_file: models/oregon/jackson/models-by-gers/1b508897-324d-465c-9c75-9eb80ce686d8.gltf
index: models/oregon/jackson/index.yaml
---

# 100011431 — Lee-Janouch House

1202 East Main Street, Medford, Jackson County, Oregon.

Status **finished**. GERS `1b508897-324d-465c-9c75-9eb80ce686d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011431.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
