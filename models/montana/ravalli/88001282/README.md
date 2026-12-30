---
nrhp_ref: '88001282'
nrhp_refs_all:
- '88001282'
name: Gill, Sherman, House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 605 N. Third
gers_id: 63af0443-3d4e-471e-a070-86d5387a13ce
status: finished
publishable: true
held_reason: null
lon: -114.15965033636365
lat: 46.25259991818182
eave_height_m: 4.5
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001282
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: Footprint 15.9x12.7m includes main block + angle bay + porch + south lean-to carport;
    modeled as such, main-block/carport split at footprint notch is interpretation.
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001282.py
model_file: models/montana/ravalli/models-by-gers/63af0443-3d4e-471e-a070-86d5387a13ce.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.15965033636365
  lat: 46.25259991818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b00000042b456b4398a5cc03ff0e7ca56204740b9e7548d398a5cc0f9ed354e54204740134dfb41388a5cc0b75acc74542047403db59f31388a5cc0949e8e6c53204740f60b76c3368a5cc03ac9569753204740024466d3368a5cc075c7629b54204740918b2084368a5cc0db029da4542047409dc31094368a5cc08141d2a7552047401ae5f450368a5cc0bcfd5eaf552047402c39dd68368a5cc06efeba2e5720474042b456b4398a5cc03ff0e7ca56204740
  bbox:
  - -114.159772
  - 46.2525459
  - -114.1595652
  - 46.2526606
  index_anchor_offset_m: 1.72
---

# 88001282 — Gill, Sherman, House

605 N. Third, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `63af0443-3d4e-471e-a070-86d5387a13ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001282.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- building is made of cut granite-like block (cut stone)
- Pattern is four-square with a truncated hip and a prominent angle bay addressing 3rd Street
- angle bay has a gable supported by scroll brackets
- gable has a full eave return, clapboard siding and a diamond patterned vent
- windows have flattened keystone arches. They are double hung, 1/1, with concrete sills
- very narrow gable roof dormer projecting to the south

## Footprint mismatch

Footprint 15.9x12.7m includes main block + angle bay + porch + south lean-to carport; modeled as such, main-block/carport split at footprint notch is interpretation.

## Gaps

- Carport extent within footprint inferred; rear/side windows inferred
- Porch column form simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml._
