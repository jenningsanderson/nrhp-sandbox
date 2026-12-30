---
nrhp_ref: '98000604'
nrhp_refs_all:
- '98000604'
name: Perry, E.C., Building
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 38731 N. Main St.
gers_id: 7532b1a5-db79-43c8-b690-5b292ba0a86a
status: finished
publishable: true
held_reason: null
lon: -122.84858614
lat: 44.70486494
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000604
  review: pipeline/manual-review/98000604-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98000604.py
model_file: models/oregon/linn/models-by-gers/7532b1a5-db79-43c8-b690-5b292ba0a86a.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.84858614
  lat: 44.70486494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000062bab5f14cb65ec00c59ddea395a46402f7df9ae52b65ec095e0c3db395a4640a6de09ac52b65ec078b9e3a8375a4640d91bc6ee4cb65ec0ef31fdb7375a464062bab5f14cb65ec00c59ddea395a4640
  bbox:
  - -122.8487966
  - 44.7048236
  - -122.8484456
  - 44.7048925
  index_anchor_offset_m: 2.87
---

# 98000604 — Perry, E.C., Building

38731 N. Main St., Scio, Linn County, Oregon.

Status **finished**. GERS `7532b1a5-db79-43c8-b690-5b292ba0a86a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000604.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
