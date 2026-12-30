---
nrhp_ref: '91000744'
nrhp_refs_all:
- '91000744'
name: Gleason Building
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 200--202 Main St.
gers_id: 61683b5f-f52b-4d80-9326-d61551daa5a6
status: finished
publishable: true
held_reason: null
lon: -114.09280208333332
lat: 46.5110898
eave_height_m: 5.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000744
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000744.py
model_file: models/montana/ravalli/models-by-gers/61683b5f-f52b-4d80-9326-d61551daa5a6.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09280208333332
  lat: 46.5110898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000006000000a7583508f3855cc092280f666e414740f409eaa5f3855cc0c4ec65db694147405697f848ef855cc0eefb81bc684147407b5fa637ed855cc0bfbf9c34684147402eaef199ec855cc08dfb45bf6c414740a7583508f3855cc092280f666e414740
  bbox:
  - -114.0929961
  - 46.5109926
  - -114.092566
  - 46.5111816
  index_anchor_offset_m: 1.64
---

# 91000744 — Gleason Building

200--202 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `61683b5f-f52b-4d80-9326-d61551daa5a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000744.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, rectangular (50'x 100' ), decorative cast concrete block building with a sloping roof hidden behind a built-up parapet
- not been painted and the raw concrete surface of the blocks remains exposed
- ashlar-faced blocks were fashioned in a design that is unique among the concrete block buildings in Stevensville
- two principal elevations face Main Street to the west and Second Street to the north
- divided into two commercial storefronts on the west elevation. Both storefronts feature recessed central entrances and full historic commercial glazing with wooden kick panels below
- Near the center of the building on the ground floor of the west elevation is a two-panel, single-light doorway that accesses the stairs to the upper level

## Gaps

- Manifest join provisional/low confidence, but footprint 15.6x30.6m matches text 50x100ft and corner siting -- corroborated, flag retained for coordinator.
- Sign band unlettered (LONESOME DOVE/DONNA'S PLACE in photo); storefront entry recess approximated on glazing plane; blade sign simplified.
- South fenestration sparse in text (upper door + chimney); south windows/ground door inference. Chimney uses accent (dark) material.
- Parapet 7.9m inferred from photo proportions; no Overture height, no dimension in text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
