---
nrhp_ref: '86002911'
nrhp_refs_all:
- '86002911'
name: Prince, Thomas, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2903 N.E. Alameda St.
gers_id: 79660a49-c344-4619-8614-ac8e86c98bd1
status: finished
publishable: true
held_reason: null
lon: -122.63561030000001
lat: 45.550483220000004
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002911.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002911.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002911
  review: pipeline/manual-review/86002911-REVIEW.md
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
source_script: pipeline/manual/86002911.py
model_file: models/oregon/multnomah/models-by-gers/79660a49-c344-4619-8614-ac8e86c98bd1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63561030000001
  lat: 45.550483220000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000724f5777aca85ec052aa8e6676c6464035e61a0bafa85ec034b9bd4978c64640f3380ce6afa85ec07c9f05fc75c6464030a24852ada85ec09b90d61874c64640724f5777aca85ec052aa8e6676c64640
  bbox:
  - -122.635736
  - 45.550418
  - -122.6355265
  - 45.5505459
  index_anchor_offset_m: 1.64
---

# 86002911 — Prince, Thomas, House

2903 N.E. Alameda St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `79660a49-c344-4619-8614-ac8e86c98bd1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002911.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
