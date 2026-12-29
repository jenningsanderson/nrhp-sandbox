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
lon: -112.10071020499998
lat: 45.871951281000065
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
