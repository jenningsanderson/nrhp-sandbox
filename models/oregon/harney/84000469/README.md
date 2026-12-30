---
nrhp_ref: '84000469'
nrhp_refs_all:
- '84000469'
name: Frenchglen Hotel
state: oregon
county: Harney
county_slug: harney
city: Frenchglen
address: OR 205
gers_id: 2716ef23-f603-45e3-85fd-0a57fa8a819c
status: finished
publishable: true
held_reason: null
lon: -118.91472733999998
lat: 42.8263884
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000469
  review: pipeline/manual-review/84000469-REVIEW.md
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
source_script: pipeline/manual/84000469.py
model_file: models/oregon/harney/models-by-gers/2716ef23-f603-45e3-85fd-0a57fa8a819c.gltf
index: models/oregon/harney/index.yaml
anchor:
  lon: -118.91472733999998
  lat: 42.8263884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000013dc38a89ba5dc0b121eea0c86945408eba8c518dba5dc0b2834a5cc7694540a06d35eb8cba5dc0788b76cbc469454013f06b2489ba5dc077291a10c6694540013dc38a89ba5dc0b121eea0c8694540
  bbox:
  - -118.9148754
  - 42.8263182
  - -118.9146205
  - 42.8264352
  index_anchor_offset_m: 2.12
---

# 84000469 — Frenchglen Hotel

OR 205, Frenchglen, Harney County, Oregon.

Status **finished**. GERS `2716ef23-f603-45e3-85fd-0a57fa8a819c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000469.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
