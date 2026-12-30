---
nrhp_ref: '91001558'
nrhp_refs_all:
- '91001558'
name: Cochran--Rice Farm Complex
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 993 N. Lane St.
gers_id: 24cc7692-cef7-4584-b7bf-b1e4d56cd1b2
status: finished
publishable: true
held_reason: null
lon: -123.05315787267757
lat: 43.80491866738647
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001558
  review: pipeline/manual-review/91001558-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges
    complex mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/91001558.py
model_file: models/oregon/lane/models-by-gers/24cc7692-cef7-4584-b7bf-b1e4d56cd1b2.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.05316308181818
  lat: 43.80492421818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000b000000d2f1e20e65c35ec06179461108e74540a7c585a867c35ec06c35351a0ae745402ad2b30f68c35ec04f7ee60709e745405fe5756968c35ec0255b5d4e09e74540cac6dee668c35ec02cc2a8ff07e745404dd6a88768c35ec002e7d6b507e74540187b2fbe68c35ec06d6fb72407e74540496760e465c35ec080cc73e904e7454008ee9b5665c35ec02090f06206e74540490b3c9c65c35ec0eb34779906e74540d2f1e20e65c35ec06179461108e74540
  bbox:
  - -123.0532777
  - 43.8048374
  - -123.0530431
  - 43.8049958
  index_anchor_offset_m: 0.74
---

# 91001558 — Cochran--Rice Farm Complex

993 N. Lane St., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `24cc7692-cef7-4584-b7bf-b1e4d56cd1b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001558.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Oversize vs house plan labelled; complex barn/shed not modelled (main house only)

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges complex mass, needs rematch | Verdict: held
