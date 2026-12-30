---
nrhp_ref: '86002777'
nrhp_refs_all:
- '86002777'
name: House at 916 Preston Avenue
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 916 Preston Ave.
gers_id: fdd49909-8857-4d4a-9ccd-30358b692566
status: finished
publishable: true
held_reason: null
lon: -115.35274216
lat: 47.59719158
eave_height_m: 3.15
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002777
  review: pipeline/manual-review/86002777-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002777.py
model_file: models/montana/sanders/models-by-gers/fdd49909-8857-4d4a-9ccd-30358b692566.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35274216
  lat: 47.59719158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 0103000000010000000500000014e2db0594d65cc0ba81a73572cc4740f56970b694d65cc0b59c95fe6fcc474026e0d74892d65cc0864c439e6ecc47404458439891d65cc020f12bd670cc474014e2db0594d65cc0ba81a73572cc4740
  bbox:
  - -115.3528267
  - 47.5971258
  - -115.3526364
  - 47.5972354
  index_anchor_offset_m: 36.66
---

# 86002777 — House at 916 Preston Avenue

916 Preston Ave., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `fdd49909-8857-4d4a-9ccd-30358b692566`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002777.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive sequence reassignment, no 916 address point; field/OSM verification needed
- Garage NW of house not modeled
- Colours from B/W photo

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/86002777-REVIEW.md`._
