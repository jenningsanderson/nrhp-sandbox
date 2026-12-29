---
nrhp_ref: '79001418'
nrhp_refs_all:
- '79001418'
name: Rolfson House
state: montana
county: Park
county_slug: park
city: Livingston
address: W of Livingston on Bozeman Rd.
gers_id: 54248395-d473-4d51-9134-aaca11b70de4
status: finished
publishable: true
held_reason: null
lon: -110.67229178299999
lat: 45.66149109200006
eave_height_m: 3.45
total_height_m: 6.28
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001418
  review: pipeline/manual-review/79001418-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 72 m2 irregular hexagon (ML), 8.5m from NRHP point; notch plausibly the
    filled-in former porch / rear porch. No nomination dimensions; size plausible for tall stone house.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79001418.py
model_file: models/montana/park/models-by-gers/54248395-d473-4d51-9134-aaca11b70de4.gltf
index: models/montana/park/index.yaml
---

# 79001418 — Rolfson House

W of Livingston on Bozeman Rd., Livingston, Park County, Montana.

Status **finished**. GERS `54248395-d473-4d51-9134-aaca11b70de4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001418.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 72 m2 irregular hexagon (ML), 8.5m from NRHP point; notch plausibly the filled-in former porch / rear porch. No nomination dimensions; size plausible for tall stone house.

## Gaps

- Stone block coursing, rail lintel, etched transom not modeled
- North dormer-gable placement inferred from text (photo is front only)
- Sandstone/shingle colours estimated (B/W photo)

## Judge / review summary

independentReview: recorded (separate agent)
