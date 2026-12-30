---
nrhp_ref: 01000828
nrhp_refs_all:
- 01000828
name: Nicolai--Cake--Olson House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1903 NE Hancock St.
gers_id: 18ced1e2-cec8-42f7-b59a-65fc9e5774ba
status: finished
publishable: true
held_reason: null
lon: -122.64645401111112
lat: 45.536664555555554
eave_height_m: 6.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000828
  review: pipeline/manual-review/01000828-REVIEW.md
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
source_script: pipeline/manual/01000828.py
model_file: models/oregon/multnomah/models-by-gers/18ced1e2-cec8-42f7-b59a-65fc9e5774ba.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64645401111112
  lat: 45.536664555555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000002e1ede7360a95ec0b0993226b3c446406fdf597160a95ec0be11ddb3aec446404030478f5fa95ec053d1b3b4aec446404030478f5fa95ec07703bb50afc4464088580e3e5ea95ec00cc39151afc44640479792405ea95ec0f717e6a9b3c44640d593f9475fa95ec0ce9838a8b3c446400b348e475fa95ec0da18e027b3c446402e1ede7360a95ec0b0993226b3c44640
  bbox:
  - -122.646512
  - 45.5365815
  - -122.6463771
  - 45.5367329
  index_anchor_offset_m: 0.97
---

# 01000828 — Nicolai--Cake--Olson House

1903 NE Hancock St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `18ced1e2-cec8-42f7-b59a-65fc9e5774ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
