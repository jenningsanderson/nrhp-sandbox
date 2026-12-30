---
nrhp_ref: '88001277'
nrhp_refs_all:
- '88001277'
name: Hoffman, Charles, House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 807 S. Third
gers_id: f3ebe1f7-79d2-4d5d-a839-850d6bf24fea
status: finished
publishable: true
held_reason: null
lon: -114.15798275333333
lat: 46.23875420666666
eave_height_m: 4.75
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001277
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: footprint 14x17.5m multi-faceted polygon fits main block + south wing;
    open SW porch lies west of south wing outside polygon (normal for open porch) and was added from photo/text.
    East projection (x5.4..7.3) modeled as rear bay - could be merged contributing garage (separate building
    per text), flagged. Front assumed west to S Third; south wing/porch placement follows footprint south
    pr…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001277.py
model_file: models/montana/ravalli/models-by-gers/f3ebe1f7-79d2-4d5d-a839-850d6bf24fea.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.15798275333333
  lat: 46.23875420666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000f0000005759805b1c8a5cc0eb820bc3911e47405c2a25ba1d8a5cc044584398911e474098cfa8af1d8a5cc0a4a833f7901e4740ebfb15d71d8a5cc0272b2bf2901e4740cd58349d1d8a5cc0edf0d7648d1e4740eb2cc4341d8a5cc0a62a6d718d1e4740097481261d8a5cc0001a4a928c1e47404b3b35971b8a5cc0b881f1c28c1e47402df477a51b8a5cc0f351eba28d1e4740e68ccd331b8a5cc0d50a2eb18d1e4740287c5b551b8a5cc05d4425bf8f1e4740a55824dc1a8a5cc03ffd67cd8f1e4740b7ac0cf41a8a5cc0dfc0e446911e474092fe03511c8a5cc0ce55f31c911e47405759805b1c8a5cc0eb820bc3911e4740
  bbox:
  - -114.1580713
  - 46.2386649
  - -114.1578894
  - 46.2388233
  index_anchor_offset_m: 2.67
---

# 88001277 — Hoffman, Charles, House

807 S. Third, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `f3ebe1f7-79d2-4d5d-a839-850d6bf24fea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001277.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- prominent, two story, wood frame building
- Roof system is multi-hipped roof pattern in the Prairie Style
- wood siding, approximately 8 inches exposure, with mitered corners
- one story, hipped roof, open front porch
- open front porch supported by two square piers
- four riser wooden step

## Footprint mismatch

Moderate: footprint 14x17.5m multi-faceted polygon fits main block + south wing; open SW porch lies west of south wing outside polygon (normal for open porch) and was added from photo/text. East projection (x5.4..7.3) modeled as rear bay - could be merged contributing garage (separate building per text), flagged. Front assumed west to S Third; south wing/porch placement follows footprint south projection.

## Gaps

- East projection identity uncertain (rear bay vs merged garage); garage not separately modeled
- Cut-away porch exact corner/form interpreted from text (not clearly visible in photo)
- North/east/rear fenestration inferred
- Dark trim colour from B&W photo; trim material renders cream

## Judge / review summary

_No judge/review summary recorded in index.yaml._
