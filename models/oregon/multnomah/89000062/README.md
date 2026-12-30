---
nrhp_ref: '89000062'
nrhp_refs_all:
- '89000062'
name: Groat--Gates House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 35 NE Twenty-second Ave.
gers_id: 417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e
status: finished
publishable: true
held_reason: null
lon: -122.64378814
lat: 45.523450000000004
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000062
  review: pipeline/manual-review/89000062-REVIEW.md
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
source_script: pipeline/manual/89000062.py
model_file: models/oregon/multnomah/models-by-gers/417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64378814
  lat: 45.523450000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006280e95935a95ec0582b24aa01c3464020bf6d5c35a95ec00739398dfec24640db070f8931a95ec0603c8386fec246401cc98a8631a95ec047ee44a401c346406280e95935a95ec0582b24aa01c34640
  bbox:
  - -122.6438819
  - 45.5233925
  - -122.6436478
  - 45.5234883
  index_anchor_offset_m: 2.1
---

# 89000062 — Groat--Gates House

35 NE Twenty-second Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000062.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
