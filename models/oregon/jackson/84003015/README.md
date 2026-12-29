---
nrhp_ref: '84003015'
nrhp_refs_all:
- '84003015'
name: Trinity Episcopal Church
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 44 N. 2nd St.
gers_id: d29a75a5-7969-42fc-b354-c3e75a3bf686
status: finished
publishable: true
held_reason: null
lon: -122.7106139
lat: 42.1956899
eave_height_m: 4.3
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003015
  review: pipeline/manual-review/84003015-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable, not held. independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003015.py
model_file: models/oregon/jackson/models-by-gers/d29a75a5-7969-42fc-b354-c3e75a3bf686.gltf
index: models/oregon/jackson/index.yaml
---

# 84003015 — Trinity Episcopal Church

44 N. 2nd St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `d29a75a5-7969-42fc-b354-c3e75a3bf686`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003015.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint merges nave+south projection (parish hall not separated in polygon); roof split nave/projection inferred from text dims; belfry height estimated from photo proportions (no heightM)
- Render iteration noted in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable, not held. independentReview: recorded (separate agent)
