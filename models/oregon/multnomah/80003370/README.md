---
nrhp_ref: '80003370'
nrhp_refs_all:
- '80003370'
name: Mock, John, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4333 N. Willamette Blvd.
gers_id: a0ca969a-6275-4a7c-9ad5-aaad943fb5bc
status: finished
publishable: true
held_reason: null
lon: -122.712089
lat: 45.5756325
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003370
  review: pipeline/manual-review/80003370-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003370.py
model_file: models/oregon/multnomah/models-by-gers/a0ca969a-6275-4a7c-9ad5-aaad943fb5bc.gltf
index: models/oregon/multnomah/index.yaml
---

# 80003370 — Mock, John, House

4333 N. Willamette Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a0ca969a-6275-4a7c-9ad5-aaad943fb5bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003370.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
