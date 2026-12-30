---
nrhp_ref: '86002787'
nrhp_refs_all:
- '86002787'
name: Ringeling House
state: montana
county: Granite
county_slug: granite
city: Philipsburg
address: Caledonian Mining Claim, E of Doe and Morse Addition
gers_id: bf5198c5-d22a-4b76-ad72-fa055368118f
status: finished
publishable: true
held_reason: null
lon: -113.2902012
lat: 46.3279446
eave_height_m: 3.45
total_height_m: 6.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002787
  review: pipeline/manual-review/86002787-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002787.py
model_file: models/montana/granite/models-by-gers/bf5198c5-d22a-4b76-ad72-fa055368118f.gltf
index: models/montana/granite/index.yaml
anchor:
  lon: -113.2902012
  lat: 46.3279446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000eb54f99e91525cc0b0a9f3a8f82947401bd9959691525cc097e5eb32fc294740378aac3594525cc067614f3bfc2947400806103e94525cc0812557b1f8294740eb54f99e91525cc0b0a9f3a8f8294740
  bbox:
  - -113.290298
  - 46.327901
  - -113.290136
  - 46.32801
  index_anchor_offset_m: 26.44
---

# 86002787 — Ringeling House

Caledonian Mining Claim, E of Doe and Morse Addition, Philipsburg, Granite County, Montana.

Status **finished**. GERS `bf5198c5-d22a-4b76-ad72-fa055368118f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002787.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Single exterior photo (looking NE); other elevations inferred
- Garage east via breezeway not separate footprint, not modeled
- Intersecting roofs simplified prisms

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/86002787-REVIEW.md`._
