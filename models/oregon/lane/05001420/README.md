---
nrhp_ref: '05001420'
nrhp_refs_all:
- '05001420'
name: Petersen Apartments
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1263 Oak St.
gers_id: 1786b48d-ee30-433e-9aba-cd9008672868
status: finished
publishable: true
held_reason: null
lon: -123.09086374444445
lat: 44.04595814444444
eave_height_m: 9.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001420
  review: pipeline/manual-review/05001420-REVIEW.md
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
source_script: pipeline/manual/05001420.py
model_file: models/oregon/lane/models-by-gers/1786b48d-ee30-433e-9aba-cd9008672868.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09086374444445
  lat: 44.04595814444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000900000090edc6cccfc55ec0560449e9e3054640ed5921f6d3c55ec0d98640e4e3054640f97a08f4d3c55ec064062ae3df054640483bc9b1d0c55ec0b70485e6df054640b37bf2b0d0c55ec0a0c8ee5dde05464096c73fd8cec55ec0ca479c5fde054640eac59adbcec55ec08ba141afe40546405a4d32cdcfc55ec0f6e16aaee405464090edc6cccfc55ec0560449e9e3054640
  bbox:
  - -123.0910621
  - 44.0458486
  - -123.0907498
  - 44.0460414
  index_anchor_offset_m: 3.39
---

# 05001420 — Petersen Apartments

1263 Oak St., Eugene, Lane County, Oregon.

Status **finished**. GERS `1786b48d-ee30-433e-9aba-cd9008672868`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001420.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
