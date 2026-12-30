---
nrhp_ref: '87001525'
nrhp_refs_all:
- '87001525'
name: Oregon Bank Building
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 905 Main St.
gers_id: 30eb9ffe-0504-43cf-80cd-2123f4597b3a
status: finished
publishable: true
held_reason: null
lon: -121.7804062
lat: 42.22708575714286
eave_height_m: 25.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001525
  review: pipeline/manual-review/87001525-REVIEW.md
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
source_script: pipeline/manual/87001525.py
model_file: models/oregon/klamath/models-by-gers/30eb9ffe-0504-43cf-80cd-2123f4597b3a.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.7804062
  lat: 42.22708575714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f1304855ee715ec07bfe0f0b101d4540257db5fef1715ec04d7bef14171d4540183cf141f4715ec02bc5e97f141d45409acc1da2f6715ec0f19e03cb111d45403c4382f3f3715ec04076cd9a0e1d4540e45f15b9f1715ec07dc800f50b1d4540f1304855ee715ec07bfe0f0b101d4540
  bbox:
  - -121.7806783
  - 42.2269274
  - -121.7801717
  - 42.2272669
  index_anchor_offset_m: 1.14
---

# 87001525 — Oregon Bank Building

905 Main St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `30eb9ffe-0504-43cf-80cd-2123f4597b3a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001525.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
