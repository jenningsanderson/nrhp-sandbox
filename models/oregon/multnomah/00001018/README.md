---
nrhp_ref: 00001018
nrhp_refs_all:
- 00001018
name: Weinhard Brewery Complex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1131-1133 W. Burnside
gers_id: 2473a59f-c9a2-4009-9285-ec56f80b9218
status: finished
publishable: true
held_reason: null
lon: -122.682619075
lat: 45.523280625
eave_height_m: 18
total_height_m: 24
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001018
  review: pipeline/manual-review/00001018-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/00001018.py
model_file: models/oregon/multnomah/models-by-gers/2473a59f-c9a2-4009-9285-ec56f80b9218.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.682619075
  lat: 45.523280625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000100000008f7637aaaeab5ec0958e835cf3c2464067203b14aaab5ec0a7f97486f3c2464061777066aaab5ec015e86e3205c34640e1575128b0ab5ec075c295fd04c3464070e4260fb0ab5ec012b3a899ffc24640b2a5a20cb0ab5ec0b3f2261affc24640db4c2abfb1ab5ec0a7ba360affc246407511f0b5b1ab5ec06775bc13fdc246408dddf41db2ab5ec013776110fdc24640dabf5719b2ab5ec01435e213fcc2464051042791b3ab5ec0c63b7606fcc246406f4be482b3ab5ec00a0962eaf8c246401166248cb0ab5ec039bb1006f9c24640a0f2f972b0ab5ec01268b0a9f3c24640b8f5e4abaeab5ec0b35f77baf3c246408f7637aaaeab5ec0958e835cf3c24640
  bbox:
  - -122.6828349
  - 45.5230518
  - -122.6822558
  - 45.5235961
  index_anchor_offset_m: 10.56
---

# 00001018 — Weinhard Brewery Complex

1131-1133 W. Burnside, Portland, Multnomah County, Oregon.

Status **finished**. GERS `2473a59f-c9a2-4009-9285-ec56f80b9218`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001018.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
