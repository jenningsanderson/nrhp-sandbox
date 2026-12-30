---
nrhp_ref: '82003727'
nrhp_refs_all:
- '82003727'
name: Wilkinson-Swem Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 217 E. Main St.
gers_id: bed7d04e-f995-4f21-bbad-b3f181c085cd
status: finished
publishable: true
held_reason: null
lon: -122.87194214285715
lat: 42.326914185714294
eave_height_m: 8.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003727
  review: pipeline/manual-review/82003727-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/82003727.py
model_file: models/oregon/jackson/models-by-gers/bed7d04e-f995-4f21-bbad-b3f181c085cd.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87194214285715
  lat: 42.326914185714294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000007000000082d358cccb75ec045decdaed6294540bb78e4b4ccb75ec03930140bd7294540f5faeeb1cfb75ec024377980dd2945401ebc1bb0d0b75ec024f5f983dc2945402c007ca6cdb75ec09e29cf17d6294540d2b71677cdb75ec09395babfd5294540082d358cccb75ec045decdaed6294540
  bbox:
  - -122.8721123
  - 42.3268356
  - -122.8718596
  - 42.3270722
  index_anchor_offset_m: 5.71
---

# 82003727 — Wilkinson-Swem Building

217 E. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `bed7d04e-f995-4f21-bbad-b3f181c085cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003727.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth 28.1m truncated vs 42.7m text (rear to alley missing)
- Bay simplified

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
