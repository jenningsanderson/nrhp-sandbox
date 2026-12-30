---
nrhp_ref: 07000493
nrhp_refs_all:
- 07000493
name: Goodwillie--Allen House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 875 NW Brooks St.
gers_id: 5b06d261-b94f-47e4-be25-a915f7bb4d97
status: finished
publishable: true
held_reason: null
lon: -121.31502498181818
lat: 44.059402354545455
eave_height_m: 3.8
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000493
  review: pipeline/manual-review/07000493-REVIEW.md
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
source_script: pipeline/manual/07000493.py
model_file: models/oregon/deschutes/models-by-gers/5b06d261-b94f-47e4-be25-a915f7bb4d97.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31502498181818
  lat: 44.059402354545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000021077f52a545ec093d629a09a0746400f0fbcb527545ec0cbb3dce396074640bc410f1027545ec02f5fa80d98074640bce24e8e27545ec0c4d6c79e98074640286b2ffd26545ec09494aaa399074640af7378ad29545ec068098dbb9c074640b5d48beb29545ec01581fb4b9c074640b58cd47b2a545ec033ae13f29c074640491bfd1e2b545ec04b8050cd9b074640b5bae69f2a545ec08d89833a9b074640021077f52a545ec093d629a09a074640
  bbox:
  - -121.3151319
  - 44.0592923
  - -121.3148797
  - 44.0594771
  index_anchor_offset_m: 2.29
---

# 07000493 — Goodwillie--Allen House

875 NW Brooks St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `5b06d261-b94f-47e4-be25-a915f7bb4d97`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000493.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Pergola not modelled; stone piers schematic porch posts
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
