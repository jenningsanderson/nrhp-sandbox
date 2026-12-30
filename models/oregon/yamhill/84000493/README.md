---
nrhp_ref: '84000493'
nrhp_refs_all:
- '84000493'
name: Smith, John T., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 414 N. College St.
gers_id: 740c53ac-00ad-419a-8aba-87f5c535d1f8
status: finished
publishable: true
held_reason: null
lon: -122.972455
lat: 45.3033686
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000493
  review: pipeline/manual-review/84000493-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84000493.py
model_file: models/oregon/yamhill/models-by-gers/740c53ac-00ad-419a-8aba-87f5c535d1f8.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -122.972455
  lat: 45.3033686
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007c98bd6c3bbe5ec01766a19dd3a646407c98bd6c3bbe5ec086713788d6a646405740a19e3ebe5ec086713788d6a646405740a19e3ebe5ec01766a19dd3a646407c98bd6c3bbe5ec01766a19dd3a64640
  bbox:
  - -122.972572
  - 45.303333
  - -122.972377
  - 45.303422
  index_anchor_offset_m: 1.82
---

# 84000493 — Smith, John T., House

414 N. College St., Newberg, Yamhill County, Oregon.

Status **finished**. GERS `740c53ac-00ad-419a-8aba-87f5c535d1f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000493.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
