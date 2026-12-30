---
nrhp_ref: '98000204'
nrhp_refs_all:
- '98000204'
name: Byberg, Peter, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 153 NW Jefferson Pl.
gers_id: d543ad5c-f921-41d2-a325-664b545f563c
status: finished
publishable: true
held_reason: null
lon: -121.32088722222223
lat: 44.053085555555555
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000204
  review: pipeline/manual-review/98000204-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98000204.py
model_file: models/oregon/deschutes/models-by-gers/d543ad5c-f921-41d2-a325-664b545f563c.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.32088722222223
  lat: 44.053085555555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000000c3ecdc98b545ec0d2890453cd064640dcb930d28b545ec004763579ca064640de21c50089545ec0637e6e68ca064640c6dff60489545ec00a67b796c9064640c713419c87545ec03aeb538ec9064640de550f9887545ec0624a24d1cb0646402bd9b11188545ec032c687d9cb064640431b800d88545ec06116da39cd0646400c3ecdc98b545ec0d2890453cd064640
  bbox:
  - -121.321034
  - 44.053026
  - -121.320776
  - 44.053141
  index_anchor_offset_m: 1.87
---

# 98000204 — Byberg, Peter, House

153 NW Jefferson Pl., Bend, Deschutes County, Oregon.

Status **finished**. GERS `d543ad5c-f921-41d2-a325-664b545f563c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000204.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
