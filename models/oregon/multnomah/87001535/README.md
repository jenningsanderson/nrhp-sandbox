---
nrhp_ref: '87001535'
nrhp_refs_all:
- '87001535'
name: Jeppesen, Peter, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4107 N. Albina Ave.
gers_id: 637d8d5d-64b5-415c-90a6-4bbcd902dd70
status: finished
publishable: true
held_reason: null
lon: -122.67481614285714
lat: 45.5535469
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001535.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001535.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001535
  review: pipeline/manual-review/87001535-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001535.py
model_file: models/oregon/multnomah/models-by-gers/637d8d5d-64b5-415c-90a6-4bbcd902dd70.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67481614285714
  lat: 45.5535469
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000649291b330ab5ec0d75dea31dbc64640d502209331ab5ec06c1dc132dbc64640c9e1389531ab5ec097321587d8c646408fa7e5072eab5ec01ab50c82d8c646409bc8cc052eab5ec007c8e1dddbc646409a3226b330ab5ec0ef8513e2dbc64640649291b330ab5ec0d75dea31dbc64640
  bbox:
  - -122.6749013
  - 45.5534823
  - -122.674684
  - 45.5535853
  index_anchor_offset_m: 3.16
---

# 87001535 — Jeppesen, Peter, House

4107 N. Albina Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `637d8d5d-64b5-415c-90a6-4bbcd902dd70`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001535.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Only front dormer modelled of four
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
