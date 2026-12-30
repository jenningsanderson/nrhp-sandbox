---
nrhp_ref: '90000286'
nrhp_refs_all:
- '90000286'
name: Mosier, Jefferson, House
state: oregon
county: Wasco
county_slug: wasco
city: Mosier
address: 704 3rd Ave.
gers_id: c3b0148a-3786-4094-b263-a83731315330
status: finished
publishable: true
held_reason: null
lon: -121.3951568
lat: 45.6822746
eave_height_m: 5.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000286
  review: pipeline/manual-review/90000286-REVIEW.md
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
source_script: pipeline/manual/90000286.py
model_file: models/oregon/wasco/models-by-gers/c3b0148a-3786-4094-b263-a83731315330.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.3951568
  lat: 45.6822746
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000052baf42f49595ec07cd2890453d74640e02c25cb49595ec0c1e270e657d746403ee76ed74b595ec08ca19c6857d74640b0743e3c4b595ec04791b58652d7464052baf42f49595ec07cd2890453d74640
  bbox:
  - -121.395254
  - 45.682206
  - -121.395092
  - 45.68237
  index_anchor_offset_m: 1.94
---

# 90000286 — Mosier, Jefferson, House

704 3rd Ave., Mosier, Wasco County, Oregon.

Status **finished**. GERS `c3b0148a-3786-4094-b263-a83731315330`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000286.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
