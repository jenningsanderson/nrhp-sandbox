---
nrhp_ref: 07000843
nrhp_refs_all:
- 07000843
name: Tarpley, Louis and Bessie, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2520 NW Westover Rd.
gers_id: b525900b-f47e-437a-b7ae-df632563bdd6
status: finished
publishable: true
held_reason: null
lon: -122.7035592
lat: 45.528562522222224
eave_height_m: 6.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000843
  review: pipeline/manual-review/07000843-REVIEW.md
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
source_script: pipeline/manual/07000843.py
model_file: models/oregon/multnomah/models-by-gers/b525900b-f47e-437a-b7ae-df632563bdd6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7035592
  lat: 45.528562522222224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000038cf222507ad5ec098906a33a9c346404a7f2f8507ad5ec032699d02aac34640ba313d6109ad5ec062c55f49a8c346406d2700b507ad5ec04da9a67fa4c3464033fe7dc605ad5ec070c108d0a5c3464020a7f97406ad5ec06383e04ca7c346401b18d41206ad5ec01b47acc5a7c34640741882d206ad5ec0c13d2a59a9c3464038cf222507ad5ec098906a33a9c34640
  bbox:
  - -122.7036975
  - 45.5284576
  - -122.7034775
  - 45.5286258
  index_anchor_offset_m: 4.81
---

# 07000843 — Tarpley, Louis and Bessie, House

2520 NW Westover Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b525900b-f47e-437a-b7ae-df632563bdd6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000843.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
