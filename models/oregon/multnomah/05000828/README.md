---
nrhp_ref: 05000828
nrhp_refs_all:
- 05000828
name: Northwest Fence and Wire Works
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 400 NE 11th Ave.
gers_id: c814ab7f-b4e8-415c-96e9-50947375baa5
status: finished
publishable: true
held_reason: null
lon: -122.65426910000001
lat: 45.526014100000005
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000828
  review: pipeline/manual-review/05000828-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000828.py
model_file: models/oregon/multnomah/models-by-gers/c814ab7f-b4e8-415c-96e9-50947375baa5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65426910000001
  lat: 45.526014100000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ad1d20f3dca95ec0f1941f0258c346400f869565e3a95ec0680d391158c34640d3e01170e3a95ec0c08b08104fc3464071789cfddca95ec04913ef004fc34640ad1d20f3dca95ec0f1941f0258c34640
  bbox:
  - -122.6545067
  - 45.5258485
  - -122.6541107
  - 45.5261251
  index_anchor_offset_m: 4.32
---

# 05000828 — Northwest Fence and Wire Works

400 NE 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c814ab7f-b4e8-415c-96e9-50947375baa5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
