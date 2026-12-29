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
lon: -114.1579885
lat: 46.2387304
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
