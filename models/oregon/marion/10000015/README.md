---
nrhp_ref: '10000015'
nrhp_refs_all:
- '10000015'
name: Salem Southern Pacific Railroad Station
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 500 13th Ave. SE
gers_id: c67a5a53-2750-4017-8ecd-1494510a64d8
status: finished
publishable: true
held_reason: null
lon: -123.0282105
lat: 44.9323194
eave_height_m: 7.6
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000015
  review: pipeline/manual-review/10000015-REVIEW.md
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
source_script: pipeline/manual/10000015.py
model_file: models/oregon/marion/models-by-gers/c67a5a53-2750-4017-8ecd-1494510a64d8.gltf
index: models/oregon/marion/index.yaml
---

# 10000015 — Salem Southern Pacific Railroad Station

500 13th Ave. SE, Salem, Marion County, Oregon.

Status **finished**. GERS `c67a5a53-2750-4017-8ecd-1494510a64d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000015.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- REA Depot (1889 Queen Anne baggage remnant, 2nd contributing building) is a separate building south of station and is NOT in this GERS footprint -- not modelled here
- Footprint wider than text central 39ft (porch/canopy included); central block rooted to footprint width

## Judge / review summary

independentReview: recorded (separate agent)
