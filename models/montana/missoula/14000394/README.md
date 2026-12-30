---
nrhp_ref: '14000394'
nrhp_refs_all:
- '14000394'
name: Milwaukee Road Railroad Substation No. 10
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 5190 Primrose Dr.
gers_id: 36879ef6-397c-4001-85eb-f117c48b01a2
status: finished
publishable: true
held_reason: null
lon: -114.16768134444445
lat: 46.928037055555556
eave_height_m: 11.42
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000394.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000394.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000394
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: ML footprint 30.4x30.4m rotated blob oversized vs ~16.2x19m T building; evidence
    T rotated -32deg (facade SSW to grade) centred in polygon.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/14000394.py
model_file: models/montana/missoula/models-by-gers/36879ef6-397c-4001-85eb-f117c48b01a2.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.16768134444445
  lat: 46.928037055555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000008375d2b1b98a5cc0eddd7aa8c876474089c27817b98a5cc0cfde7426c87647406cf420f3b78a5cc0bcdddca9ca7647403470f6bdbc8a5cc0131736b9ce764740dac534d3bd8a5cc0d3478556cc764740ff428f18bd8a5cc0f1d6f9b7cb7647407570557ebe8a5cc0052049a4c8764740832a7f08bb8a5cc0421658b6c57647408375d2b1b98a5cc0eddd7aa8c8764740
  bbox:
  - -114.1678768
  - 46.9279087
  - -114.1674774
  - 46.9281837
  index_anchor_offset_m: 0.93
---

# 14000394 — Milwaukee Road Railroad Substation No. 10

5190 Primrose Dr., Missoula, Missoula County, Montana.

Status **finished**. GERS `36879ef6-397c-4001-85eb-f117c48b01a2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000394.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- T-shaped Industrial-style brick building
- 2-1/2 story section attached to a two story section to the south
- south section measures 53 x 17 feet
- 17 x 5-foot pedimented gable roofed brick vestibule projects from the east bay
- sandstone panel etched with SUBSTATION No. 10
- flat roof sheathed in asphalt concealed behind parapet walls

## Footprint mismatch

ML footprint 30.4x30.4m rotated blob oversized vs ~16.2x19m T building; evidence T rotated -32deg (facade SSW to grade) centred in polygon.

## Gaps

- Photos PDF not digitized; photos viewed embedded in Text PDF pp.57-72
- North block width/depth inferred from T plan + photos (only south section dimensioned)
- Broken/plywood window states simplified; interior crane/pit not modeled
- Catenary wires omitted, bracket modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
