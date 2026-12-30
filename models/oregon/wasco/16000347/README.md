---
nrhp_ref: '16000347'
nrhp_refs_all:
- '16000347'
name: Antelope School
state: oregon
county: Wasco
county_slug: wasco
city: Antelope
address: 45500 McGreer St.
gers_id: 44351dea-d774-4814-8057-1624ed6f21a8
status: finished
publishable: true
held_reason: null
lon: -120.72385158888889
lat: 44.91308455555556
eave_height_m: 5.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000347
  review: pipeline/manual-review/16000347-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/16000347.py
model_file: models/oregon/wasco/models-by-gers/44351dea-d774-4814-8057-1624ed6f21a8.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -120.72385158888889
  lat: 44.91308455555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e8717385522e5ec0dc9e20b1dd7446402f7df9ae522e5ec02ff99ffcdd744640cbd4c9be502e5ec040e88f1fe074464070b1a206532e5ec04a568f45e4744640d559d2f6542e5ec0a4a7c821e27446406f7abc35552e5ec0b66ede93e2744640ebc37aa3562e5ec010786000e174464064bb31f3532e5ec036a8a21ddc744640e8717385522e5ec0dc9e20b1dd744640
  bbox:
  - -120.724038
  - 44.9129674
  - -120.7236783
  - 44.9132163
  index_anchor_offset_m: 2.11
---

# 16000347 — Antelope School

45500 McGreer St., Antelope, Wasco County, Oregon.

Status **finished**. GERS `44351dea-d774-4814-8057-1624ed6f21a8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
