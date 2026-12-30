---
nrhp_ref: '91000422'
nrhp_refs_all:
- '91000422'
name: Stoltz House
state: montana
county: Stillwater
county_slug: stillwater
city: Park City
address: 405 SW. First St.
gers_id: a43986e2-217a-42a3-8436-6520972b5171
status: finished
publishable: true
held_reason: null
lon: -108.91289315299997
lat: 45.62903197000003
eave_height_m: 3.35
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000422
  review: pipeline/manual-review/91000422-REVIEW.md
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
source_script: pipeline/manual/91000422.py
model_file: models/montana/stillwater/models-by-gers/a43986e2-217a-42a3-8436-6520972b5171.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -108.91610539999999
  lat: 45.62792678
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000c0b8af5ea03a5bc053e68b625ed046408aa251cba03a5bc0f74663a362d046401e59541fa33a5bc0bc00a02f62d04640536fb2b2a23a5bc083e0f1ed5dd04640c0b8af5ea03a5bc053e68b625ed04640
  bbox:
  - -108.9162062
  - 45.6278665
  - -108.9160382
  - 45.6280102
  index_anchor_offset_m: 278.31
---

# 91000422 — Stoltz House

405 SW. First St., Park City, Stillwater County, Montana.

Status **finished**. GERS `a43986e2-217a-42a3-8436-6520972b5171`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000422.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rear wing/enclosed NW porch inferred within rectangle
- Scalloped gable shingles not textured
- Dormers simplified gable forms

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/91000422-REVIEW.md`._
