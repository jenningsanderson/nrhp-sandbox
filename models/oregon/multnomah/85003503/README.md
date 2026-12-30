---
nrhp_ref: '85003503'
nrhp_refs_all:
- '85003503'
name: Pallay Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 231--239 N.W. Third Ave.
gers_id: c407ac9e-ff73-41f4-91ef-6c2fff54cf4e
status: finished
publishable: true
held_reason: null
lon: -122.67373383333334
lat: 45.525127233333336
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003503
  review: pipeline/manual-review/85003503-REVIEW.md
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
source_script: pipeline/manual/85003503.py
model_file: models/oregon/multnomah/models-by-gers/c407ac9e-ff73-41f4-91ef-6c2fff54cf4e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67373383333334
  lat: 45.525127233333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000004533aa671cab5ec04eaac7c738c3464098a432c51cab5ec0ad3c372339c34640c56faf7122ab5ec0725298f738c346403099cf5e22ab5ec09eb5db2e34c346400f7c0c561cab5ec02d9ed55d34c346404533aa671cab5ec04eaac7c738c34640
  bbox:
  - -122.6739773
  - 45.52503
  - -122.6736045
  - 45.5251812
  index_anchor_offset_m: 5.19
---

# 85003503 — Pallay Building

231--239 N.W. Third Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c407ac9e-ff73-41f4-91ef-6c2fff54cf4e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003503.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
