---
nrhp_ref: '100002598'
nrhp_refs_all:
- '100002598'
name: Wennerberg, John B., Barn
state: oregon
county: Yamhill
county_slug: yamhill
city: Carlton
address: 501 S Park St.
gers_id: e9de7ae2-7cde-48f4-af5f-996bfaa2c59b
status: finished
publishable: true
held_reason: null
lon: -123.17823595827426
lat: 45.29099906718065
eave_height_m: 5.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002598
  review: pipeline/manual-review/100002598-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 387m2 vs 54x52ft barn (261m2); merges former
    outbuilding/breezeway mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint
    387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/100002598.py
model_file: models/oregon/yamhill/models-by-gers/e9de7ae2-7cde-48f4-af5f-996bfaa2c59b.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.17828377777778
  lat: 45.290991999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000900000047e5266a69cb5ec0166bb8c83da546402fa3586e69cb5ec05e4bc8073da54640f03504c765cb5ec0bd5301f73ca5464037fc6eba65cb5ec0435376fa41a546408fab915d69cb5ec0e44a3d0b42a546407769c36169cb5ec0f7e978cc40a54640f33cb83b6bcb5ec0c765dcd440a54640c3b81b446bcb5ec0e6e61bd13da5464047e5266a69cb5ec0166bb8c83da54640
  bbox:
  - -123.178422
  - 45.290923
  - -123.178084
  - 45.291078
  index_anchor_offset_m: 3.83
---

# 100002598 — Wennerberg, John B., Barn

501 S Park St., Carlton, Yamhill County, Oregon.

Status **finished**. GERS `e9de7ae2-7cde-48f4-af5f-996bfaa2c59b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002598.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- West strip not modelled; shared polygon split needed

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint 387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch
