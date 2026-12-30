---
nrhp_ref: 09000815
nrhp_refs_all:
- 09000815
name: Winnett Block
state: montana
county: Petroleum
county_slug: petroleum
city: Winnett
address: 301 E. Main St.
gers_id: fb6fa8b8-077a-43a6-8569-d630b5add3a6
status: finished
publishable: true
held_reason: null
lon: -108.34888375999999
lat: 47.0043571
eave_height_m: 8.15
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000815
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture/OSM rectangle approx 21.5x23.0m vs nomination 75x75ft (22.86x22.86m),
    used as-is; east-wall jog and NE chimney projections are not in the footprint (east wall modeled straight,
    chimneys added as projections).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/09000815.py
model_file: models/montana/petroleum/models-by-gers/fb6fa8b8-077a-43a6-8569-d630b5add3a6.gltf
index: models/montana/petroleum/index.yaml
anchor:
  lon: -108.34888375999999
  lat: 47.0043571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000002d9f9bec55165bc068a4ef7f918047401058defa55165bc054c2b8c08a8047401ea2766451165bc01e0b1baf8a8047403ce9335651165bc033ed516e918047402d9f9bec55165bc068a4ef7f91804740
  bbox:
  - -108.3489978
  - 47.0042323
  - -108.3487144
  - 47.0044403
  index_anchor_offset_m: 3.11
---

# 09000815 — Winnett Block

301 E. Main St., Winnett, Petroleum County, Montana.

Status **finished**. GERS `fb6fa8b8-077a-43a6-8569-d630b5add3a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000815.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- flat-roofed rectangular two story commercial building constructed of sandstone blocks
- The flat roof is concealed by a stone parapet. The building measures 75' by 75'.
- faces south, fronting Main Street, with the west elevation functioning as a secondary facade
- main floor of the south (front) elevation is divided into three bays separated by sandstone columns
- stringcourse of white painted sandstone marks the division between the first and second floors
- The second floor contains twelve one-over-one double-hung wood sash windows

## Footprint mismatch

Minor: Overture/OSM rectangle approx 21.5x23.0m vs nomination 75x75ft (22.86x22.86m), used as-is; east-wall jog and NE chimney projections are not in the footprint (east wall modeled straight, chimneys added as projections).

## Gaps

- Photos PDF is NPS not-digitized placeholder; nomination photos viewed embedded in Text PDF pp.39-47 instead
- Parapet height 8.15m is Overture ML (no NRHP dimension); NE chimney 11.3m by photo proportion
- East-wall jog 22ft from south end not modeled (straight footprint wall); chimney projections added outside footprint
- North/east window spacing approximated from text counts + photos; sign plaque has no lettering
- 2005 non-contributing shed and hardware store 5ft east not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
