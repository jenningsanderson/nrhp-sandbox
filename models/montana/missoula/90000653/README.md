---
nrhp_ref: '90000653'
nrhp_refs_all:
- '90000653'
name: Gleim Building
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 265 W. Front St.
gers_id: eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa
status: finished
publishable: true
held_reason: null
lon: -113.99792996000001
lat: 46.8713569
eave_height_m: 9.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000653
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Footprint rotated rectangle 18.4x8.1m: facade is NE short side (8.1m, photo proportion),
    depth includes rear concrete-block addition + 2-story deck; main/addition split inferred. If long
    side were facade it would contradict 2-bay photo.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000653.py
model_file: models/montana/missoula/models-by-gers/eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99792996000001
  lat: 46.8713569
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000be99e2bbde7f5cc080af3264866f4740c50666e0db7f5cc02486d3388a6f4740d6e1e82add7f5cc00034efdd8b6f4740764309e9df7f5cc0fc82273e886f4740be99e2bbde7f5cc080af3264866f4740
  bbox:
  - -113.9980414
  - 46.8712888
  - -113.9977952
  - 46.8714559
  index_anchor_offset_m: 2.25
---

# 90000653 — Gleim Building

265 W. Front St., Missoula, Missoula County, Montana.

Status **finished**. GERS `eaf4cd8d-9ab4-46a4-b7ee-07f97234b4aa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000653.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story, stretcher bond brick, vernacular commercial building with two bays, a flat front roof and stepped parapet
- cornice is plain sheet metal with a band of checkerboard headers
- bays and the corner of the building are defined by brick pilasters with extending capitals
- checkerboard, horizontal stretcher, one-foot-wide belt course separates the first from the second floor
- slightly recessed entryway features double oak doors with transoms. The two doors are divided by a brick column
- sides of the building is stretcher bond, low-fire brick without windows

## Footprint mismatch

Footprint rotated rectangle 18.4x8.1m: facade is NE short side (8.1m, photo proportion), depth includes rear concrete-block addition + 2-story deck; main/addition split inferred. If long side were facade it would contradict 2-bay photo.

## Gaps

- Main-block depth (12m of 18.4m footprint) split vs rear addition/deck inferred
- Plaque text not lettered (geometry only)
- Stepped parapet subtle in B&W photo

## Judge / review summary

_No judge/review summary recorded in index.yaml._
