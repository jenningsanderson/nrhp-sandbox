---
nrhp_ref: '89000083'
nrhp_refs_all:
- '89000083'
name: Kuehle, Henry, Investment Property
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 210--13 SE 12th
gers_id: 0725bef2-08cc-48c5-9ac5-db9205b7cd53
status: finished
publishable: true
held_reason: null
lon: -122.65388864444445
lat: 45.52123518888889
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000083
  review: pipeline/manual-review/89000083-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000083.py
model_file: models/oregon/multnomah/models-by-gers/0725bef2-08cc-48c5-9ac5-db9205b7cd53.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65388864444445
  lat: 45.52123518888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000039ebf8d4d6a95ec07f935cb4b6c24640bc6df0cfd6a95ec0d628da0bbbc2464072535e86daa95ec011e56613bbc24640c651b989daa95ec0a2abbe04b8c24640969c6e34dba95ec0cc2a6c06b8c246408a7b8736dba95ec0af5fb01bb6c246400e60dbecd9a95ec0f0202c19b6c2464079a004ecd9a95ec0259012bbb6c2464039ebf8d4d6a95ec07f935cb4b6c24640
  bbox:
  - -122.6540047
  - 45.5211822
  - -122.6537361
  - 45.5213341
  index_anchor_offset_m: 6.49
---

# 89000083 — Kuehle, Henry, Investment Property

210--13 SE 12th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `0725bef2-08cc-48c5-9ac5-db9205b7cd53`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000083.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
