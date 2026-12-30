---
nrhp_ref: '96001603'
nrhp_refs_all:
- '96001603'
name: Railroad Depot
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: 701 Railroad St.
gers_id: 0cbc9038-483b-4c81-b503-a0d76c00ea49
status: finished
publishable: true
held_reason: null
lon: -114.47623805999999
lat: 47.0023805
eave_height_m: 4.37
total_height_m: 8.03
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001603.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001603.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001603
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: 39.0x10.7m rotated rectangle fits depot; projecting south bay and north
    vestibule project beyond footprint rectangle, trackside platform outside footprint.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/96001603.py
model_file: models/montana/mineral/models-by-gers/0cbc9038-483b-4c81-b503-a0d76c00ea49.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.47623805999999
  lat: 47.0023805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000934ec9de779e5cc0a43c4e2c4b8047405279e008779e5cc01f80d4264e804740d10bd2e77e9e5cc071b43e405280474012e1babd7f9e5cc0f570b8454f804740934ec9de779e5cc0a43c4e2c4b804740
  bbox:
  - -114.4765467
  - 47.0022941
  - -114.4760153
  - 47.0025101
  index_anchor_offset_m: 4.04
---

# 96001603 — Railroad Depot

701 Railroad St., Alberton, Mineral County, Montana.

Status **finished**. GERS `0cbc9038-483b-4c81-b503-a0d76c00ea49`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001603.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three entry bays to the north, the central bay being gabled
- projecting bay on the south wall beneath the eave extension
- clapboard with board and batten in the gable ends
- vertical beaded tongue and groove in the lower one-third wall panel
- freight door is in the east-south wall and east gable end
- decorative knee braces beneath the eaves and three interior brick chimneys

## Footprint mismatch

Minor: 39.0x10.7m rotated rectangle fits depot; projecting south bay and north vestibule project beyond footprint rectangle, trackside platform outside footprint.

## Gaps

- Exact window/door spacing along long facades interpreted from oblique photos; counts approximate
- Heights by photo proportion (eave 3.8m, ridge 6.9m); no dimensioned elevation in nomination
- Door leaf color darkened by overlay; shared trim material is cream, not dark grey

## Judge / review summary

_No judge/review summary recorded in index.yaml._
