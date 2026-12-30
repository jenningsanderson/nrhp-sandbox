---
nrhp_ref: '90000837'
nrhp_refs_all:
- '90000837'
name: Mathieson--Worthington House
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 885 McVey Ave.
gers_id: 16290898-714b-4138-abc4-03568825d30b
status: finished
publishable: true
held_reason: null
lon: -122.67036611111111
lat: 45.409044744444444
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000837.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000837.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000837
  review: pipeline/manual-review/90000837-REVIEW.md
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
source_script: pipeline/manual/90000837.py
model_file: models/oregon/clackamas/models-by-gers/16290898-714b-4138-abc4-03568825d30b.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.67036611111111
  lat: 45.409044744444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000084c42c6ae6aa5ec04dfb41b85db44640bf1bc17ce8aa5ec041c351a85db446409ba10271e8aa5ec06649809a5ab44640bfa89322e8aa5ec02588049d5ab446409529e620e8aa5ec0843419445ab44640ba92d38de6aa5ec07e2f2a4e5ab44640e311818fe6aa5ec0b442eca75ab44640604a6e5ee6aa5ec0dec199a95ab4464084c42c6ae6aa5ec04dfb41b85db44640
  bbox:
  - -122.6704399
  - 45.4090047
  - -122.6703106
  - 45.4091101
  index_anchor_offset_m: 2.09
---

# 90000837 — Mathieson--Worthington House

885 McVey Ave., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `16290898-714b-4138-abc4-03568825d30b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000837.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
