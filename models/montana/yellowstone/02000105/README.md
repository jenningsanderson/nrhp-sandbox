---
nrhp_ref: '02000105'
nrhp_refs_all:
- '02000105'
name: Electric Building
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 113-115 Broadway
gers_id: 5ef1fcb5-83e2-4baf-b086-e92db5cebe57
status: finished
publishable: true
held_reason: null
lon: -108.50685514
lat: 45.784426100000005
eave_height_m: 5.0
total_height_m: 20.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000105
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000105.py
model_file: models/montana/yellowstone/models-by-gers/5ef1fcb5-83e2-4baf-b086-e92db5cebe57.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50685514
  lat: 45.784426100000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000a000000a5715e526b205bc04d744ccc69e44640aa285e656d205bc00f1ce1fe6de44640c83e6df96d205bc01b6e765a6de44640b38d89de73205bc03cb36ecd67e446402a093f2773205bc0e9e85d6166e44640366f415b73205bc09cc1df2f66e4464001e951a772205bc0207821c264e44640548b886272205bc079d78f0365e44640ef80fcb671205bc0c70446a863e44640a5715e526b205bc04d744ccc69e44640
  bbox:
  - -108.5070721
  - 45.7842913
  - -108.5065504
  - 45.7846068
  index_anchor_offset_m: 4.23
---

# 02000105 — Electric Building

113-115 Broadway, Billings, Yellowstone County, Montana.

Status **finished**. GERS `5ef1fcb5-83e2-4baf-b086-e92db5cebe57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000105.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- five-story commercial block of eclectic early Modern design
- building is 50' wide and 140' deep with five full floors
- plan is rectangular with the floors inset at the sides on floors two through five, to provide light wells
- roof is single sloped from front to back with an elevator penthouse and two towers
- brick side and rear walls. The west (primary) facade is finished with terra cotta-faced concrete block
- front facade is broken into three parts with flanking vertical elements that are reflected in the lower bay and extend above the main roofline terminating in capped towers

## Gaps

- Footprint-vs-text mismatch flagged: OSM footprint ~36x17 m vs text 42.7x15.2 m; modeled within footprint, facade bay rhythm from photo p.1.
- No Overture height; floor/parapet/tower heights inferred. Lettering (THE MONTANA POWER CO) shown as band, not text geometry; milk-glass panels as pale slot panels, indirect lighting not emissive.
- Side light-well insets simplified to stepped upper-floor massing; rear fire escape simplified to platforms/ladder; rooftop mechanicals/antennae omitted except penthouse + flagpole.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
