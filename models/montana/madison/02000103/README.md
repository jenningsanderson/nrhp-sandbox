---
nrhp_ref: '02000103'
nrhp_refs_all:
- '02000103'
name: Byam, Dr. Don L., House
state: montana
county: Madison
county_slug: madison
city: Nevada City
address: Main St.
gers_id: 2bbbaea5-3096-4338-b4b3-7f9932e199f8
status: finished
publishable: true
held_reason: null
lon: -111.96843656000001
lat: 45.307445539999996
eave_height_m: 5.55
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000103
  review: pipeline/manual-review/02000103-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 69m2 rect matches documented 18x40ft main block; addition/jail not in
    footprint
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000103.py
model_file: models/montana/madison/models-by-gers/2bbbaea5-3096-4338-b4b3-7f9932e199f8.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -111.96843656000001
  lat: 45.307445539999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000003154493fafd5bc01217dbff5ba7464038c6a931fcfd5bc05be9b5d958a74640b5183c4cfbfd5bc0bbdd81f057a746404bc741aef9fd5bc0720ba7165ba7464003154493fafd5bc01217dbff5ba74640
  bbox:
  - -111.9685177
  - 45.3073712
  - -111.9683643
  - 45.3074951
  index_anchor_offset_m: 11.31
---

# 02000103 — Byam, Dr. Don L., House

Main St., Nevada City, Madison County, Montana.

Status **finished**. GERS `2bbbaea5-3096-4338-b4b3-7f9932e199f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000103.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 69m2 rect matches documented 18x40ft main block; addition/jail not in footprint

## Judge / review summary

independentReview: recorded (separate agent)
