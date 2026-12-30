---
nrhp_ref: 08001227
nrhp_refs_all:
- 08001227
name: L and L Building
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 2624 Minnesota Ave.
gers_id: 5601c4c2-c51b-47a4-ab53-79c0f3e3c984
status: finished
publishable: true
held_reason: null
lon: -108.50251531428572
lat: 45.78089162857143
eave_height_m: 2.99
total_height_m: 9.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001227
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08001227.py
model_file: models/montana/yellowstone/models-by-gers/5601c4c2-c51b-47a4-ab53-79c0f3e3c984.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50251531428572
  lat: 45.78089162857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000006943b40c27205bc0fb73d190f1e34640202922c32a205bc0156f641ef9e346404f93196f2b205bc022c1f979f8e346407efd101b2c205bc02e138fd5f7e34640c817a36428205bc07f582547f0e346409eb29aae27205bc06d01a1f5f0e346406943b40c27205bc0fb73d190f1e34640
  bbox:
  - -108.502692
  - 45.7807702
  - -108.5023834
  - 45.78104
  index_anchor_offset_m: 2.29
---

# 08001227 — L and L Building

2624 Minnesota Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `5601c4c2-c51b-47a4-ab53-79c0f3e3c984`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001227.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, two-part western commercial brick building with an Italianate influence
- measuring approximately 100 feet by 25 feet
- narrow main facade fronts north onto Minnesota Avenue and the west facade extends along South 27th Street
- cast iron storefront and intermediate cornice
- storefront wraps around the corner of the building and extends one bay south on the west elevation
- bracketed and ornamented sheet metal cornice on the north and west elevations

## Gaps

- Overture ML height 2.99m rejected; parapet 8.6m/cap 9.05m by photo proportion vs 7.6m front width
- Angled recessed entry approximated as flat centred double door with platform
- Sheet-metal cornice ornament simplified to bands+modillions; fluted pilasters as plain strips
- East/south infilled openings shown as brick panels with stone outlines per text
- Interior photos pp.17,19 not used for exterior geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
