---
nrhp_ref: '97000134'
nrhp_refs_all:
- '97000134'
name: Stephens, James B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825 S.E. 12th St.
gers_id: 44b1bd8d-d188-47a7-b209-db4145beaa90
status: finished
publishable: true
held_reason: null
lon: -122.65396932000002
lat: 45.5096361
eave_height_m: 7.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000134
  review: pipeline/manual-review/97000134-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000134.py
model_file: models/oregon/multnomah/models-by-gers/44b1bd8d-d188-47a7-b209-db4145beaa90.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65396932000002
  lat: 45.5096361
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000857f6cedd8a95ec0e896676f3ac14640bb1f01edd8a95ec02ead86c43dc146409b3c6535dda95ec05d3123bc3dc1464095206d2ddda95ec0addada673ac14640857f6cedd8a95ec0e896676f3ac14640
  bbox:
  - -122.6541265
  - 45.5095949
  - -122.6538651
  - 45.5096975
  index_anchor_offset_m: 2.32
---

# 97000134 — Stephens, James B., House

1825 S.E. 12th St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `44b1bd8d-d188-47a7-b209-db4145beaa90`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000134.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
