---
nrhp_ref: '88001279'
nrhp_refs_all:
- '88001279'
name: Blood, Oliver, House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 524 S. First St.
gers_id: de1b2967-1c9d-4b11-8ee9-cf886e51e6ed
status: finished
publishable: true
held_reason: null
lon: -114.15464638
lat: 46.24213642
eave_height_m: 7.25
total_height_m: 9.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001279
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture rectangle 11.32x9.34m is the house+porch envelope with no porch
    or bay projections; wrap porch (W+N) and N/S gable bays are sculpted inside that envelope rather than
    projecting beyond it.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001279.py
model_file: models/montana/ravalli/models-by-gers/de1b2967-1c9d-4b11-8ee9-cf886e51e6ed.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.15464638
  lat: 46.24213642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000c16fe8d2e4895cc0ddfb0a88ff1e4740b35c363ae7895cc0ad1b4a48ff1e47408aaf7614e7895cc0913c2185fc1e474097c228ade4895cc02b5d0bc4fc1e4740c16fe8d2e4895cc0ddfb0a88ff1e4740
  bbox:
  - -114.154738
  - 46.2420813
  - -114.1545823
  - 46.2421732
  index_anchor_offset_m: 1.47
---

# 88001279 — Blood, Oliver, House

524 S. First St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `de1b2967-1c9d-4b11-8ee9-cf886e51e6ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001279.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- prominent, 1 1/2 story, wood frame, transitional style residence
- hip roof axis running perpendicular to 1st Street
- steep, 12/12 pitched gables
- One prominent wall dormer faces 1st Street
- gable bay projecting south toward DeSmet has an angle bay on the first floor with a square bay above
- full width and wrap-around front porch supported by Doric columns

## Footprint mismatch

Minor: Overture rectangle 11.32x9.34m is the house+porch envelope with no porch or bay projections; wrap porch (W+N) and N/S gable bays are sculpted inside that envelope rather than projecting beyond it.

## Gaps

- Footprint is a plain 11.32x9.34m rectangle envelope; porch/bays sculpted inside it, polygon has no projections
- Only one exterior photo (NW view); rear/south fenestration inferred regular
- Porch curve approximated with chamfered roof segment; shrubs/fence in photo not modeled
- Overture ML height 7.25m reinterpreted: eave 4.7, ridge 8.35, chimney 9.05 by photo proportion

## Judge / review summary

_No judge/review summary recorded in index.yaml._
