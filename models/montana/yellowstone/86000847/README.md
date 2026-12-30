---
nrhp_ref: '86000847'
nrhp_refs_all:
- '86000847'
name: Masonic Temple
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 2806 Third Ave. N
gers_id: 2d4c9247-fd13-4670-ada7-f4b681409c76
status: finished
publishable: true
held_reason: null
lon: -108.50755741428573
lat: 45.783548214285716
eave_height_m: 5.0
total_height_m: 16.82
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000847
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: footprint rectangle 42.9x15.6m rotated 34.4deg fits text/photos; tiny SE-corner
    notch in polygon ignored.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000847.py
model_file: models/montana/yellowstone/models-by-gers/2d4c9247-fd13-4670-ada7-f4b681409c76.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50755741428573
  lat: 45.783548214285716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000f20baf2479205bc039b46dbd4be446404bcadde778205bc0eb1626f84be446409e66dc2f7a205bc0cc0bb08f4ee44640af5b04c67a205bc0d7b331c04fe446402343d83a82205bc0edc6719648e44640beb1b15c80205bc0012a66ce44e44640f20baf2479205bc039b46dbd4be44640
  bbox:
  - -108.5079486
  - 45.7833498
  - -108.5073795
  - 45.7836838
  index_anchor_offset_m: 9.65
---

# 86000847 — Masonic Temple

2806 Third Ave. N, Billings, Yellowstone County, Montana.

Status **finished**. GERS `2d4c9247-fd13-4670-ada7-f4b681409c76`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000847.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 3 1/2 story, rectangular-shaped, Second Renaissance Revival style masonry building
- primary facade, which faces north on 3rd Avenue, is seven bays wide
- slightly-projecting, grand scale pedimented central entrance
- entire north and east facades are faced with buff colored brick
- pair of engaged, fluted, terra cotta columns with Ionic capitals
- east facade of the building, which faces North Broadway

## Footprint mismatch

Minor: footprint rectangle 42.9x15.6m rotated 34.4deg fits text/photos; tiny SE-corner notch in polygon ignored.

## Gaps

- No Overture height; heights estimated from 3.5 stories + photo proportion (manifest 5.0m area-default rejected)
- West/south red brick not distinguished - single wall material in glTF writer
- Storefront signage/lettering omitted; compass-square keystone rendered as disc only
- Interior lodge rooms (Photos pp.5,7) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
