---
nrhp_ref: 09000531
nrhp_refs_all:
- 09000531
name: Iron Workers' Cottage
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 40 Wilbur St.
gers_id: 9f9660c6-9ba8-4c76-9c79-8b212c6e886c
status: finished
publishable: true
held_reason: null
lon: -122.66337784444444
lat: 45.412796344444445
eave_height_m: 3.0
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000531.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000531.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000531
  review: pipeline/manual-review/09000531-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/09000531.py
model_file: models/oregon/clackamas/models-by-gers/9f9660c6-9ba8-4c76-9c79-8b212c6e886c.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.66337784444444
  lat: 45.412796344444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000029bb4f4475aa5ec06e15c440d7b44640887bd1c375aa5ec0e7994d36d4b446404d0a986574aa5ec0ab538ac2d3b4464065ab26e373aa5ec0c289e8d7d6b4464065355d4f74aa5ec02df823fbd6b44640a7dfcf3a74aa5ec0e5bbef73d7b44640be07f9ea74aa5ec0035fd1add7b44640dc7cc80075aa5ec027214729d7b4464029bb4f4475aa5ec06e15c440d7b44640
  bbox:
  - -122.6634378
  - 45.4127124
  - -122.6633232
  - 45.412832
  index_anchor_offset_m: 3.33
---

# 09000531 — Iron Workers' Cottage

40 Wilbur St., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `9f9660c6-9ba8-4c76-9c79-8b212c6e886c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000531.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
