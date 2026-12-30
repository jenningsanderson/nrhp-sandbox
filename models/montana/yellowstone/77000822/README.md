---
nrhp_ref: '77000822'
nrhp_refs_all:
- '77000822'
name: North, Austin, House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 622 N. 29th St.
gers_id: baf6c6f3-928c-4b78-acbd-5000f43263cf
status: finished
publishable: true
held_reason: null
lon: -108.51220903999999
lat: 45.786309700000004
eave_height_m: 5.0
total_height_m: 11.78
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000822.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000822.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000822
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: ML rectangle 11.7x10.1m omits turret, porch and solarium projections; those
    are modeled at the SE/front/SW corners per S7+photo and overhang the polygon slightly rather than
    being squeezed inside it.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/77000822.py
model_file: models/montana/yellowstone/models-by-gers/baf6c6f3-928c-4b78-acbd-5000f43263cf.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.51220903999999
  lat: 45.786309700000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000052bd9069c8205bc0d0a1670ea4e44640a609db4fc6205bc064b72ae4a5e4464076f5cf78c7205bc051b69267a8e446403aeb538ec9205bc05160a692a6e4464052bd9069c8205bc0d0a1670ea4e44640
  bbox:
  - -108.512302
  - 45.7862566
  - -108.512104
  - 45.7863893
  index_anchor_offset_m: 1.54
---

# 77000822 — North, Austin, House

622 N. 29th St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `baf6c6f3-928c-4b78-acbd-5000f43263cf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77000822.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and one half story medieval-appearing structure nicknamed The Castle
- brick and light-colored sandstone structure has a large three-story turret on the southeast corner
- turret terminates in a pronounced battlement of brick with sandstone cappings
- building is raised a half-story above grade
- foundation of rusticated native stone
- porch of semi-circular arches, two of which are on the front of the projecting porch and single similar arches outline each side

## Footprint mismatch

Minor: ML rectangle 11.7x10.1m omits turret, porch and solarium projections; those are modeled at the SE/front/SW corners per S7+photo and overhang the polygon slightly rather than being squeezed inside it.

## Gaps

- Evergreen obscures right portion of front facade in the only photo; front-right windows inferred from S7 window description
- Rear 1-story brick garage (S7) is behind the building, outside footprint, not modeled
- Roof covering/color not stated; dark slate-like roof inferred from B&W photo tone
- Heights by photo proportion; area-default 5.0/9.77m rejected as too low for raised 2.5 stories

## Judge / review summary

_No judge/review summary recorded in index.yaml._
