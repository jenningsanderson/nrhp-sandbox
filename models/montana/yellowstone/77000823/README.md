---
nrhp_ref: '77000823'
nrhp_refs_all:
- '77000823'
name: O'Donnell, I. D., House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 105 Clark Ave.
gers_id: 9b0bd79f-fd73-4db1-8bf6-18c3e8e2665b
status: finished
publishable: true
held_reason: null
lon: -108.51829742857142
lat: 45.78039985714286
eave_height_m: 6.42
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000823.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000823.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000823
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: main rectangle + SE porch protrusion fit polygon; east porch run is flush
    with east footprint edge (no separate porch polygon), tower centred inside SE corner.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/77000823.py
model_file: models/montana/yellowstone/models-by-gers/9b0bd79f-fd73-4db1-8bf6-18c3e8e2665b.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.51829742857142
  lat: 45.78039985714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000001a6cea3c2a215bc084d89942e7e34640d7fa22a12d215bc0b35c363ae7e34640067fbf982d215bc09ed0eb4fe2e34640782634492c215bc09ed0eb4fe2e34640782634492c215bc063d2df4be1e3464032aeb8382a215bc0334e4354e1e346401a6cea3c2a215bc084d89942e7e34640
  bbox:
  - -108.51841
  - 45.780313
  - -108.518202
  - 45.780495
  index_anchor_offset_m: 2.21
---

# 77000823 — O'Donnell, I. D., House

105 Clark Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `9b0bd79f-fd73-4db1-8bf6-18c3e8e2665b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77000823.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and one half story frame mansion
- three story octagonal tower sits at the southeast corner
- single story entry porch wrapped around the house and tower
- Full height bay windows are found on the east and west facades
- second story bay window projects from the south facade
- steep hip roof, the octagonal roof over the tower

## Footprint mismatch

Minor: main rectangle + SE porch protrusion fit polygon; east porch run is flush with east footprint edge (no separate porch polygon), tower centred inside SE corner.

## Gaps

- North/west fenestration inferred (only SE photo)
- Interior stained/leaded glass represented as dark glazing + mullions, no color evidence in B&W photo
- Porch east run flush with footprint east edge; exact wrap depth inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
