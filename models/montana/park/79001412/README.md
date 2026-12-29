---
nrhp_ref: '79001412'
nrhp_refs_all:
- '79001412'
name: Ebert Ranch
state: montana
county: Park
county_slug: park
city: Livingston
address: U.S. 89
gers_id: 6acdf9ba-25fc-4691-899c-2961e915624c
status: finished
publishable: true
held_reason: null
lon: -110.52035466099994
lat: 45.70073865900008
eave_height_m: 3.7
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001412
  review: pipeline/manual-review/79001412-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'Footprint 19.8 x 10.1m (199 m2) vs nomination plan 32x56 ft (9.75x17.07m, 166 m2):
    ML outline likely includes porch/bay. Front width 10.1m matches 32ft. Acceptable, flagged.'
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79001412.py
model_file: models/montana/park/models-by-gers/6acdf9ba-25fc-4691-899c-2961e915624c.gltf
index: models/montana/park/index.yaml
---

# 79001412 — Ebert Ranch

U.S. 89, Livingston, Park County, Montana.

Status **finished**. GERS `6acdf9ba-25fc-4691-899c-2961e915624c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001412.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.8 x 10.1m (199 m2) vs nomination plan 32x56 ft (9.75x17.07m, 166 m2): ML outline likely includes porch/bay. Front width 10.1m matches 32ft. Acceptable, flagged.

## Gaps

- Garage behind house (hip roof, sheet-metal cupola, weathervane) excluded - separate building
- Ashlar coursing/red mortar, porch mansard shingle detail not modeled
- Dormer placement inferred (text: three dormers; photo shows front gable + tower)
- Sandstone/shingle colours estimated (B/W photo; text: local sandstone)

## Judge / review summary

independentReview: recorded (separate agent)
