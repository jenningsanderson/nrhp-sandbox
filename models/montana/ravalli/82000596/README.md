---
nrhp_ref: '82000596'
nrhp_refs_all:
- '82000596'
name: May, George, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 100 Park Ave.
gers_id: f974ff15-0a8f-4bff-89c0-7a0449b20a20
status: finished
publishable: true
held_reason: null
lon: -114.08462708571429
lat: 46.50886328571429
eave_height_m: 6.75
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000596
  review: pipeline/manual-review/82000596-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 197m2 incl wraparound veranda; main inset, veranda to envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82000596.py
model_file: models/montana/ravalli/models-by-gers/f974ff15-0a8f-4bff-89c0-7a0449b20a20.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08462708571429
  lat: 46.50886328571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000b8b475cb69855cc095302eb0224147408802c7af69855cc01d28a6c1234147408dfb45bf6c855cc02f1dce572441474057cede196d855cc043dce6d7204147401245926a69855cc0ae36b522204147407724a82b69855cc0a73ffb9122414740b8b475cb69855cc095302eb022414740
  bbox:
  - -114.084784
  - 46.5087932
  - -114.0845441
  - 46.5089216
  index_anchor_offset_m: 11.21
---

# 82000596 — May, George, House

100 Park Ave., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `f974ff15-0a8f-4bff-89c0-7a0449b20a20`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82000596.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 197m2 incl wraparound veranda; main inset, veranda to envelope

## Judge / review summary

independentReview: recorded (separate agent)
