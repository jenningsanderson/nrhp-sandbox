---
nrhp_ref: '74001099'
nrhp_refs_all:
- '74001099'
name: Alta Ranger Station
state: montana
county: Ravalli
county_slug: ravalli
city: Conner
address: S of Conner in Bitterroot National Forest
gers_id: f875e5c3-948b-44b1-b458-60fba503b134
status: finished
publishable: true
held_reason: null
lon: -114.29958856
lat: 45.6188732
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001099
  review: pipeline/manual-review/74001099-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'True'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001099.py
model_file: models/montana/ravalli/models-by-gers/f875e5c3-948b-44b1-b458-60fba503b134.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.29958856
  lat: 45.6188732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000b4e55c8a2b935cc06d6d86c036cf4640b4f9c9622c935cc0540bdb0539cf4640428067d62d935cc08a52e7f637cf4640780c8ffd2c935cc0a3b492b135cf4640b4e55c8a2b935cc06d6d86c036cf4640
  bbox:
  - -114.2996727
  - 45.6188261
  - -114.2995325
  - 45.6189277
  index_anchor_offset_m: 6.91
---

# 74001099 — Alta Ranger Station

S of Conner in Bitterroot National Forest, Conner, Ravalli County, Montana.

Status **finished**. GERS `f875e5c3-948b-44b1-b458-60fba503b134`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001099.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: polygon 67m2 vs nomination 14x16ft cabin (21m2), ~3x area
- saddle-notch corners / mud chinking not modeled, color only
- small frame toilet on site not modeled

## Judge / review summary

independentReview: recorded (separate agent)
