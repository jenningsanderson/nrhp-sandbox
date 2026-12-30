---
nrhp_ref: '81000484'
nrhp_refs_all:
- '81000484'
name: Waucoma Hotel
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 2nd St.
gers_id: 07a5bde3-593d-4fc8-a073-846b69485cad
status: finished
publishable: true
held_reason: null
lon: -121.51256245714285
lat: 45.70943414285715
eave_height_m: 13.5
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000484.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000484.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000484
  review: pipeline/manual-review/81000484-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000484.py
model_file: models/oregon/hood_river/models-by-gers/07a5bde3-593d-4fc8-a073-846b69485cad.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51256245714285
  lat: 45.70943414285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002c4bcf4fcc605ec0bfcaebd2d0da4640f4082417d2605ec0a1832ee1d0da4640c484871fd2605ec069cb14cec9da464027a5a0dbcb605ec0f252fbbec9da4640ebe813d4cb605ec01e49ee55d0da464062d45a3dcc605ec0f45377c0d0da46402c4bcf4fcc605ec0bfcaebd2d0da4640
  bbox:
  - -121.5128249
  - 45.7092818
  - -121.5124407
  - 45.7094995
  index_anchor_offset_m: 7.84
---

# 81000484 — Waucoma Hotel

2nd St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `07a5bde3-593d-4fc8-a073-846b69485cad`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000484.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
