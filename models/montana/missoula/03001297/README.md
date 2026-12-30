---
nrhp_ref: 03001297
nrhp_refs_all:
- 03001297
name: Reid House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 526 E. Front
gers_id: ec404ced-520a-4f46-82f4-54ceeb704705
status: finished
publishable: true
held_reason: null
lon: -113.98804205714285
lat: 46.869158542857136
eave_height_m: 6.25
total_height_m: 11.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001297
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/03001297.py
model_file: models/montana/missoula/models-by-gers/ec404ced-520a-4f46-82f4-54ceeb704705.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.98804205714285
  lat: 46.869158542857136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000a6e9584a3b7f5cc0ae4be889426f47409f3a56293d7f5cc0aea70cd2426f4740408e41823d7f5cc0c252b8793e6f47400bf4e4f53b7f5cc010f0ff3e3e6f47408843dbd63b7f5cc068ed11c53f6f4740c48c3a843b7f5cc0b0b37cb83f6f4740a6e9584a3b7f5cc0ae4be889426f4740
  bbox:
  - -113.9881292
  - 46.8690871
  - -113.9879938
  - 46.8692267
  index_anchor_offset_m: 2.28
---

# 03001297 — Reid House

526 E. Front, Missoula, Missoula County, Montana.

Status **finished**. GERS `ec404ced-520a-4f46-82f4-54ceeb704705`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001297.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story wood-frame building constructed on a mortared river-stone foundation
- simple rectangle set under a cross-gable roof
- two-story tower component at the southwest corner
- full-length open front porch
- two-story structural window bay on the east elevation
- restored copper steeple atop the tower

## Gaps

- TEXT/PHOTO DISAGREE: text 'full-length open front porch'; photos pp.1,3,7 porch only east of exposed SW tower - sculpted per photo.
- Porch projects south beyond Overture footprint; east bay/rear-east volume merged in footprint step at v=-2.51 (provisional medium match).
- Eave 6.25m Overture ML; ridge/spire photo ratio. Chimney inferred (not described).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
