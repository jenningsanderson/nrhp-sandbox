---
nrhp_ref: '85002515'
nrhp_refs_all:
- '85002515'
name: Prescott, Clarence R., House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: University of Montana
gers_id: eee6f413-02d5-416e-85c4-163d35225910
status: finished
publishable: true
held_reason: null
lon: -113.98098672
lat: 46.86148896
eave_height_m: 5.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002515.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002515.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002515
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: OSM footprint plain rectangle 18.5x9.0m with no L notch, porch, or bay detail. Model
    L-plan + wraparound porch fitted inside rectangle; N/S bays and rear shed vestibule protrude slightly
    beyond footprint edges per text/photos.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85002515.py
model_file: models/montana/missoula/models-by-gers/eee6f413-02d5-416e-85c4-163d35225910.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.98098672
  lat: 46.86148896
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000aae8b413ca7e5cc01866fc56466e4740aae8b413ca7e5cc0aebb79aa436e4740a7c4bf19c67e5cc0aebb79aa436e4740a7c4bf19c67e5cc01866fc56466e4740aae8b413ca7e5cc01866fc56466e4740
  bbox:
  - -113.9810838
  - 46.86144
  - -113.9808411
  - 46.8615216
  index_anchor_offset_m: 2.06
---

# 85002515 — Prescott, Clarence R., House

University of Montana, Missoula, Missoula County, Montana.

Status **finished**. GERS `eee6f413-02d5-416e-85c4-163d35225910`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85002515.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- "L"-shaped, two-and-one-half story wood frame residence
- hip roof with intersecting gables in each facade facing north, south, east and west
- porch covering the front entrance wraps fully around the north and west (front) facades
- round, wooden columns with Doric capitals resting on square, paneled, wooden piers
- Windows on the second floor of the main facade are doubled, while in the attic they are tripled
- Bay windows are located on both the north and south facades

## Footprint mismatch

OSM footprint plain rectangle 18.5x9.0m with no L notch, porch, or bay detail. Model L-plan + wraparound porch fitted inside rectangle; N/S bays and rear shed vestibule protrude slightly beyond footprint edges per text/photos.

## Gaps

- L-plan internal split (main/NE wing/porch strips) interpreted within rectangular footprint; exact bay angles approximated as shallow boxes
- Heights by photo proportion (2.5 story); Overture height null, manifest area-default total 8.92m too low for steep gables
- Manifest match confidence low/provisional (OSM footprint named Prescott House supports identity)
- Outbuildings not modeled: stone storage shed east, wood garage northeast, privy (Photos pp.11,13,15)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
