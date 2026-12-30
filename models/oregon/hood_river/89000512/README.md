---
nrhp_ref: '89000512'
nrhp_refs_all:
- '89000512'
name: Duckwall, John C., House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 811 Oak St.
gers_id: 7271ba75-c529-4214-b61c-5411decc859b
status: finished
publishable: true
held_reason: null
lon: -121.51934911111113
lat: 45.70852077777778
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000512
  review: pipeline/manual-review/89000512-REVIEW.md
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
source_script: pipeline/manual/89000512.py
model_file: models/oregon/hood_river/models-by-gers/7271ba75-c529-4214-b61c-5411decc859b.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51934911111113
  lat: 45.70852077777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e7340bb43b615ec062105839b4da4640336abe4a3e615ec044f7ac6bb4da464075594c6c3e615ec0111e6d1cb1da46406f9c14e63d615ec07026a60bb1da4640b18ba2073e615ec0adc090d5adda4640e14389963c615ec03c4d66bcadda464011c8258e3c615ec0b37dc85baeda46408255f5f23b615ec0e2016553aeda4640e7340bb43b615ec062105839b4da4640
  bbox:
  - -121.519435
  - 45.708427
  - -121.519269
  - 45.708631
  index_anchor_offset_m: 0.91
---

# 89000512 — Duckwall, John C., House

811 Oak St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `7271ba75-c529-4214-b61c-5411decc859b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000512.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Curvilinear porch approximated straight
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
