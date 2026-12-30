---
nrhp_ref: '91000063'
nrhp_refs_all:
- '91000063'
name: Van Dellen, John and Murta, House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 400 E. Eighth St.
gers_id: 2efb2ff9-afde-48ea-99c6-6796e1ad7905
status: finished
publishable: true
held_reason: null
lon: -121.1838862888889
lat: 45.597126044444444
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000063
  review: pipeline/manual-review/91000063-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000063.py
model_file: models/oregon/wasco/models-by-gers/2efb2ff9-afde-48ea-99c6-6796e1ad7905.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.1838862888889
  lat: 45.597126044444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000ad8493d9c54b5ec0bcadf4da6ccc46408498f0f0c34b5ec0100eac996bcc46405bf1683ec24b5ec0e4068daa70cc4640542b5d0bc44b5ec0c62f61d971cc46409bee2bc5c44b5ec0e5c40dae6fcc46403c592030c54b5ec0bba184f46fcc4640ad6d8ac7c54b5ec05c435f306ecc46403cb54478c54b5ec051dd5cfc6dcc4640ad8493d9c54b5ec0bcadf4da6ccc4640
  bbox:
  - -121.1839508
  - 45.5970337
  - -121.1837307
  - 45.5972244
  index_anchor_offset_m: 3.11
---

# 91000063 — Van Dellen, John and Murta, House

400 E. Eighth St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `2efb2ff9-afde-48ea-99c6-6796e1ad7905`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
