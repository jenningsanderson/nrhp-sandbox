---
nrhp_ref: '13000153'
nrhp_refs_all:
- '13000153'
name: Babcock Theatre Building
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 114-124 N. 28th & 2808-2812 2nd Aves.
gers_id: 2549b0e7-d913-45a6-b587-65d354c02125
status: finished
publishable: true
held_reason: null
lon: -108.50670117142856
lat: 45.782642071428576
eave_height_m: 6.5
total_height_m: 21.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000153
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture hexagon ~42.7x45.7m with NE chamfer matches text 140x150 ft and
    cut-away NE corner bay; theatre/light-court/retail split inside footprint is interpretation.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/13000153.py
model_file: models/montana/yellowstone/models-by-gers/2549b0e7-d913-45a6-b587-65d354c02125.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50670117142856
  lat: 45.782642071428576
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000027a3ca306e205bc0ab69cd4532e44640d0d1aa9674205bc0840200112ce44640b5430df06e205bc037001b1021e4464007a0ac7367205bc0a49de45828e44640812216316c205bc01620c0d831e44640271c30fe6c205bc0a4d46f7033e4464027a3ca306e205bc0ab69cd4532e44640
  bbox:
  - -108.507116
  - 45.782259
  - -108.5063142
  - 45.7828198
  index_anchor_offset_m: 11.55
---

# 13000153 — Babcock Theatre Building

114-124 N. 28th & 2808-2812 2nd Aves., Billings, Yellowstone County, Montana.

Status **finished**. GERS `2549b0e7-d913-45a6-b587-65d354c02125`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000153.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- massive two-story commercial brick building
- rectangular in shape, measuring 140' by 150'
- main facades are the north, which faces Second Avenue North, and the east facade
- theatre elements rising to 55' at the auditorium and 70' at the fly loft
- theatre auditorium roof is bowed and edged with a concrete parapet wall
- buff face brick on the street facades

## Footprint mismatch

Minor: Overture hexagon ~42.7x45.7m with NE chamfer matches text 140x150 ft and cut-away NE corner bay; theatre/light-court/retail split inside footprint is interpretation.

## Gaps

- TEXT-ONLY: Photos PDF is the NPS not-digitized placeholder (rendered and verified); no nomination photo was available to compare — photo-vs-render shows placeholder vs render.
- 2-story base parapet height 9.6m estimated (transom at 10 ft + second floor + cornice); auditorium 55 ft and fly loft 70 ft are text heights.
- Theatre/light-court internal split (u=21m) and marquee sign lettering inferred/not modelled; neon script not modelled.
- South-centre interior fill and exact bay widths are interpretation of the 9-bay description.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
