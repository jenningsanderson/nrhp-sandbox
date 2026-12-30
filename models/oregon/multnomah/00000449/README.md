---
nrhp_ref: 00000449
nrhp_refs_all:
- 00000449
name: Villa St. Clara Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 909 SW Twelfth Ave.
gers_id: bd89aae8-1665-4aad-b929-1fa0135ce572
status: finished
publishable: true
held_reason: null
lon: -122.6852607125
lat: 45.5191316625
eave_height_m: 19.5
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000449
  review: pipeline/manual-review/00000449-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/00000449.py
model_file: models/oregon/multnomah/models-by-gers/bd89aae8-1665-4aad-b929-1fa0135ce572.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6852607125
  lat: 45.5191316625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000001ae6badfd7ab5ec05fe8b6e974c2464072924149dcab5ec0bdfe243e77c24640e2a6abe0dcab5ec07758970975c246400cc79860ddab5ec0d105f52d73c2464006973380dcab5ec0d780adb772c2464047c8409eddab5ec07a14538e6ec24640c0ab8a15daab5ec0ab4203b16cc246401ae6badfd7ab5ec05fe8b6e974c24640
  bbox:
  - -122.6854015
  - 45.518942
  - -122.6850509
  - 45.519264
  index_anchor_offset_m: 7.76
---

# 00000449 — Villa St. Clara Apartments

909 SW Twelfth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `bd89aae8-1665-4aad-b929-1fa0135ce572`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000449.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
