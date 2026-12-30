---
nrhp_ref: '96000980'
nrhp_refs_all:
- '96000980'
name: Green Lantern Saloon
state: oregon
county: Malheur
county_slug: malheur
city: Nyssa
address: 11 S. 1st St.
gers_id: cf4b3fca-150f-4278-839a-3674f11de340
status: finished
publishable: true
held_reason: null
lon: -116.99389124
lat: 43.87630056
eave_height_m: 5.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000980
  review: pipeline/manual-review/96000980-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000980.py
model_file: models/oregon/malheur/models-by-gers/cf4b3fca-150f-4278-839a-3674f11de340.gltf
index: models/oregon/malheur/index.yaml
anchor:
  lon: -116.99389124
  lat: 43.87630056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006f5c6b949a3f5dc07e73daae2bf04540eb121fe99d3f5dc03db25eb12bf045404a3261ea9d3f5dc0d307dc0429f04540cf7bad959a3f5dc08009810129f045406f5c6b949a3f5dc07e73daae2bf04540
  bbox:
  - -116.9940134
  - 43.8762514
  - -116.9938098
  - 43.8763334
  index_anchor_offset_m: 1.87
---

# 96000980 — Green Lantern Saloon

11 S. 1st St., Nyssa, Malheur County, Oregon.

Status **finished**. GERS `cf4b3fca-150f-4278-839a-3674f11de340`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000980.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
