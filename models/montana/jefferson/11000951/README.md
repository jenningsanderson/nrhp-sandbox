---
nrhp_ref: '11000951'
nrhp_refs_all:
- '11000951'
name: Modern Hotel
state: montana
county: Jefferson
county_slug: jefferson
city: Whitehall
address: Legion Ave, & Main St.
gers_id: 1d73ca6e-0436-431b-aee1-d4a6937914ff
status: finished
publishable: true
held_reason: null
lon: -112.09970357142856
lat: 45.870453714285716
eave_height_m: 7.3
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000951.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000951.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000951
  review: pipeline/manual-review/11000951-REVIEW.md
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
source_script: pipeline/manual/11000951.py
model_file: models/montana/jefferson/models-by-gers/1d73ca6e-0436-431b-aee1-d4a6937914ff.gltf
index: models/montana/jefferson/index.yaml
anchor:
  lon: -112.09970357142856
  lat: 45.870453714285716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000007000000dee4b7e864065cc0861e317a6eef46407905a22765065cc0caa99d616aef4640ec2e505260065cc0f47002d369ef464016dc0f7860065cc0b9a6406667ef4640b83b6bb75d065cc096d05d1267ef4640f46dc1525d065cc0bc934f8f6def4640dee4b7e864065cc0861e317a6eef4640
  bbox:
  - -112.099924
  - 45.870333
  - -112.099446
  - 45.870559
  index_anchor_offset_m: 183.01
---

# 11000951 — Modern Hotel

Legion Ave, & Main St., Whitehall, Jefferson County, Montana.

Status **finished**. GERS `1d73ca6e-0436-431b-aee1-d4a6937914ff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000951.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Stepped ML polygon merges additions N/W; zones inferred
- Canted SE entry added as feature; ML corner not canted
- Photos PDF not digitized; Text PDF photo pages used

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/11000951-REVIEW.md`._
