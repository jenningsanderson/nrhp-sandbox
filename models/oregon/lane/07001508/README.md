---
nrhp_ref: 07001508
nrhp_refs_all:
- 07001508
name: Creswell Public Library and Civic Improvement Club Clubhouse
state: oregon
county: Lane
county_slug: lane
city: Creswell
address: 195 S. 2nd St.
gers_id: bbefa7db-0d00-4ab1-b37b-f113137c61b4
status: finished
publishable: true
held_reason: null
lon: -123.0213259
lat: 43.9162509
eave_height_m: 3.7
total_height_m: 6.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001508
  review: pipeline/manual-review/07001508-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 19.7m incl rear additions, east 8.1m vs 25ft main width; fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/07001508.py
model_file: models/oregon/lane/models-by-gers/bbefa7db-0d00-4ab1-b37b-f113137c61b4.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.02135224285713
  lat: 43.916265471428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000523f14715fc15ec01dc70f9546f54540a20271685bc15ec089d9267046f54540dda7f45d5bc15ec01ca732d648f54540d0c254e95dc15ec0649bafed48f545401da5b7e45dc15ec09f99bbf149f54540dbc6fa615fc15ec0ec9227ff49f54540523f14715fc15ec01dc70f9546f54540
  bbox:
  - -123.0214503
  - 43.9162121
  - -123.0212016
  - 43.9163207
  index_anchor_offset_m: 2.66
---

# 07001508 — Creswell Public Library and Civic Improvement Club Clubhouse

195 S. 2nd St., Creswell, Lane County, Oregon.

Status **finished**. GERS `bbefa7db-0d00-4ab1-b37b-f113137c61b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001508.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.7m incl rear additions, east 8.1m vs 25ft main width; fit good.

## Gaps

- Porch railing simplified; bell tower removed (not modelled, per text); additions sized to footprint

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
