---
nrhp_ref: '92000663'
nrhp_refs_all:
- '92000663'
name: Ashland Masonic Lodge Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 25 N. Main St.
gers_id: 7ec41e0d-5c73-4600-a7be-c3bb411cfdab
status: finished
publishable: true
held_reason: null
lon: -122.71582973333334
lat: 42.19705006666667
eave_height_m: 11.0
total_height_m: 11.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000663.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000663.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000663
  review: pipeline/manual-review/92000663-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92000663.py
model_file: models/oregon/jackson/models-by-gers/7ec41e0d-5c73-4600-a7be-c3bb411cfdab.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71582973333334
  lat: 42.19705006666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000014799274cdad5ec013acbbc337194540d2e5289bcdad5ec02952abf93b194540c99a47b4d3ad5ec07c98bd6c3b194540c3503d88d3ad5ec04fb0ff3a371945402a7e422cd1ad5ec00113b8753719454014799274cdad5ec013acbbc337194540
  bbox:
  - -122.7160464
  - 42.196998
  - -122.715665
  - 42.1971428
  index_anchor_offset_m: 3.07
---

# 92000663 — Ashland Masonic Lodge Building

25 N. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `7ec41e0d-5c73-4600-a7be-c3bb411cfdab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000663.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 3rd-story front extent (54ft) approximated within rectangular footprint; party-wall sides modelled with sparse windows though joined to neighbours; no Overture height (est. 11.45)
- Render1->2 + independent-review render3 recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)
