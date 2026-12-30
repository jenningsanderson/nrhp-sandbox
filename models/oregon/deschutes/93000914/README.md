---
nrhp_ref: '93000914'
nrhp_refs_all:
- '93000914'
name: Deschutes County Library
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 507 NW. Wall St.
gers_id: 7a2f403a-5416-42f8-8139-5369367b43a6
status: finished
publishable: true
held_reason: null
lon: -121.31759717272726
lat: 44.056293836363636
eave_height_m: 3.55
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000914.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000914.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000914
  review: pipeline/manual-review/93000914-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 924m2 rotated complex incl 1957 north addition; east front edge matches
    photo orientation. Fit acceptable, addition labelled.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000914.py
model_file: models/oregon/deschutes/models-by-gers/7a2f403a-5416-42f8-8139-5369367b43a6.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31759717272726
  lat: 44.056293836363636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000001e1bdc3150545ec00d5f155e38074640464662dd53545ec09a4f0c7f3c0746400992d2c757545ec0dfe6e84c350746408d79c2b755545ec03f0ffffa3207464051a3906456545ec0e76d11bd310746409fe74f1b55545ec0eda64a4a300746404643c6a354545ec040b91226310746408e26721c53545ec09a94826e2f07464007d90d3650545ec0f16b7fc234074640c49e2c6b51545ec038fe9f1e360746401e1bdc3150545ec00d5f155e38074640
  bbox:
  - -121.3178577
  - 44.056135
  - -121.3173947
  - 44.0565337
  index_anchor_offset_m: 5.3
---

# 93000914 — Deschutes County Library

507 NW. Wall St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `7a2f403a-5416-42f8-8139-5369367b43a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000914.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 924m2 rotated complex incl 1957 north addition; east front edge matches photo orientation. Fit acceptable, addition labelled.

## Gaps

- I-plan volumes composed within rotated footprint; siding texture not modelled; addition massing approx

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
