---
nrhp_ref: '79002122'
nrhp_refs_all:
- '79002122'
name: Starkey-McCully Block
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 223-233 Commercial St., NE
gers_id: 4387dc35-bd20-4dcb-be9d-f319702358ac
status: finished
publishable: true
held_reason: null
lon: -123.0401708629443
lat: 44.942027155166414
eave_height_m: 8.8
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002122
  review: pipeline/manual-review/79002122-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/79002122.py
model_file: models/oregon/marion/models-by-gers/4387dc35-bd20-4dcb-be9d-f319702358ac.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04015514999999
  lat: 44.942036099999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000060000001da386808dc25ec044801d499378464031f54e6095c25ec0e884d0419778464072ca373696c25ec059541fa397784640f40478c196c25ec04e3c0c529578464052fb63108ec25ec02d5e2c0c917846401da386808dc25ec044801d4993784640
  bbox:
  - -123.0404514
  - 44.9419265
  - -123.0398866
  - 44.9421276
  index_anchor_offset_m: 1.58
---

# 79002122 — Starkey-McCully Block

223-233 Commercial St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `4387dc35-bd20-4dcb-be9d-f319702358ac`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002122.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth ~47m oversize rear mass in slices, assumptive

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
