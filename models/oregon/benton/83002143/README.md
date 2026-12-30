---
nrhp_ref: '83002143'
nrhp_refs_all:
- '83002143'
name: Woodward, Elias, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 442 NW 4th St.
gers_id: 80be9b58-e06e-49ec-be77-49b905df5736
status: finished
publishable: true
held_reason: null
lon: -123.26032618461538
lat: 44.568426023076924
eave_height_m: 5.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002143
  review: pipeline/manual-review/83002143-REVIEW.md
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
source_script: pipeline/manual/83002143.py
model_file: models/oregon/benton/models-by-gers/80be9b58-e06e-49ec-be77-49b905df5736.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26032618461538
  lat: 44.568426023076924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000fde2ad4ea9d05ec0bb5e9a22c048464015fa0560a8d05ec0455c4aa7bf484640459847a3a7d05ec08be83290c2484640fd2d01f8a7d05ec0c6d2d1bbc24846406f2efeb6a7d05ec0aed282bcc3484640df56d526a9d05ec013f4177ac4484640c714072ba9d05ec007bc276ac4484640a30ada3faad05ec0ddf4c2f8c4484640d879c0e1aad05ec06d73637ac2484640bb078d05aad05ec0f06b2409c2484640c17fa955aad05ec0c149e4ccc0484640f7c6b546a9d05ec03e0fa441c0484640fde2ad4ea9d05ec0bb5e9a22c0484640
  bbox:
  - -123.2604298
  - 44.5683488
  - -123.2602318
  - 44.5685111
  index_anchor_offset_m: 0.55
---

# 83002143 — Woodward, Elias, House

442 NW 4th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `80be9b58-e06e-49ec-be77-49b905df5736`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002143.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
