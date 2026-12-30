---
nrhp_ref: '100005343'
nrhp_refs_all:
- '100005343'
name: Fogelbo House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 8740 SW Oleson Road
gers_id: 4234be86-5131-49bf-aa92-82edc756ec02
status: finished
publishable: true
held_reason: null
lon: -122.7667731
lat: 45.4565703125
eave_height_m: 3.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005343
  review: pipeline/manual-review/100005343-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100005343.py
model_file: models/oregon/washington/models-by-gers/4234be86-5131-49bf-aa92-82edc756ec02.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.7667731
  lat: 45.4565703125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000148cef3012b15ec020afacd96fba4640bc2f1d2911b15ec0554ca59f70ba4640f1283a3712b15ec09baa7b6473ba464020ef552b13b15ec0dd859cad72ba4640e9a4ad0015b15ec0ae354a4d71ba46401f31d52714b15ec0eb11b4136fba4640b5b1c86512b15ec0a3e9ec6470ba4640148cef3012b15ec020afacd96fba4640
  bbox:
  - -122.7669069
  - 45.4565148
  - -122.7666724
  - 45.4566465
  index_anchor_offset_m: 1.32
---

# 100005343 — Fogelbo House

8740 SW Oleson Road, Portland, Washington County, Oregon.

Status **finished**. GERS `4234be86-5131-49bf-aa92-82edc756ec02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005343.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- SUBSTITUTE: NPS Text/Photos PDFs not digitized (stub); Oregon SHPO nomination copy used and labelled

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
