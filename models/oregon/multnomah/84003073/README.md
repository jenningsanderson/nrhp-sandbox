---
nrhp_ref: '84003073'
nrhp_refs_all:
- '84003073'
name: Calumet Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 620 SW Park St.
gers_id: 8570205d-b8d2-4a8c-be04-f3443107a1ad
status: finished
publishable: true
held_reason: null
lon: -122.68019511666667
lat: 45.51983191666667
eave_height_m: 19.8
total_height_m: 22.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003073
  review: pipeline/manual-review/84003073-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 15.2x30.4m matches 50x100ft; west front e0, blank north/south sides respected
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003073.py
model_file: models/oregon/multnomah/models-by-gers/8570205d-b8d2-4a8c-be04-f3443107a1ad.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68019511666667
  lat: 45.51983191666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000060b58d9a8aab5ec01d8f19a88cc246405f251fbb8bab5ec0c627ae7488c24640c2a15cbf85ab5ec0e57adb4c85c24640f8d15f9e84ab5ec03de2468089c246405675a09886ab5ec01edd088b8ac2464060b58d9a8aab5ec01d8f19a88cc24640
  bbox:
  - -122.6804035
  - 45.519693
  - -122.6799694
  - 45.5199175
  index_anchor_offset_m: 3.02
---

# 84003073 — Calumet Hotel

620 SW Park St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8570205d-b8d2-4a8c-be04-f3443107a1ad`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003073.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 15.2x30.4m matches 50x100ft; west front e0, blank north/south sides respected

## Gaps

- Render1 checked: mansard/dormers/blank side read correctly, no geometry change; balconettes/keystones/cartouches simplified; sign lettering not modeled; dormer eyebrow vs pediment distinction simplified
- Height from 6.5-story proportions; Overture heightM 25.9 higher than modeled 23.3

## Judge / review summary

independentReview: recorded (separate agent)
