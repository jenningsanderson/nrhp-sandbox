---
nrhp_ref: '89000080'
nrhp_refs_all:
- '89000080'
name: Munsell, William O., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1507 SE Alder
gers_id: 163bcab8-5b7a-41a0-9280-554e404e79a6
status: finished
publishable: true
held_reason: null
lon: -122.65037092
lat: 45.5181381
eave_height_m: 4.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000080
  review: pipeline/manual-review/89000080-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000080.py
model_file: models/oregon/multnomah/models-by-gers/163bcab8-5b7a-41a0-9280-554e404e79a6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65037092
  lat: 45.5181381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c014d4a6a0a95ec07ce6f6dc53c2464049b3c3a9a0a95ec0e347461850c24640fcab22379ea95ec0fb89141450c24640740d33349ea95ec09428c5d853c24640c014d4a6a0a95ec07ce6f6dc53c24640
  bbox:
  - -122.6504311
  - 45.5180688
  - -122.650281
  - 45.5181843
  index_anchor_offset_m: 1.72
---

# 89000080 — Munsell, William O., House

1507 SE Alder, Portland, Multnomah County, Oregon.

Status **finished**. GERS `163bcab8-5b7a-41a0-9280-554e404e79a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000080.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
