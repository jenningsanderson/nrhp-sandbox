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
lon: -122.6801865
lat: 45.5198053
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
