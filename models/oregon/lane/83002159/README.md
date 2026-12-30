---
nrhp_ref: '83002159'
nrhp_refs_all:
- '83002159'
name: Springfield General Hospital
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 846 F St.
gers_id: 40a0a9f3-ab2c-4759-8663-95666dd42445
status: finished
publishable: true
held_reason: null
lon: -123.01436426507163
lat: 44.05165087737531
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002159
  review: pipeline/manual-review/83002159-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint oversize
  gaps_count: 1
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83002159.py
model_file: models/oregon/lane/models-by-gers/40a0a9f3-ab2c-4759-8663-95666dd42445.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.01435402857143
  lat: 44.051665771428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000070000002956b208eac05ec0d06adcf6980646406b0025f4e9c05ec0198ee733a0064640d50c045cebc05ec0ea094b3ca0064640ff8bb15debc05ec061ca1bbb9f064640c8a0c9b4ecc05ec031467fc39f06464028d714c8ecc05ec0dba2cc06990646402956b208eac05ec0d06adcf698064640
  bbox:
  - -123.014452
  - 44.0515431
  - -123.0142794
  - 44.051765
  index_anchor_offset_m: 1.84
---

# 83002159 — Springfield General Hospital

846 F St., Springfield, Lane County, Oregon.

Status **finished**. GERS `40a0a9f3-ab2c-4759-8663-95666dd42445`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002159.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint oversize

## Gaps

- Oversize/rear addition merged labelled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/83002159-REVIEW.md`._
