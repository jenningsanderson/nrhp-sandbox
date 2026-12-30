---
nrhp_ref: '89000109'
nrhp_refs_all:
- '89000109'
name: Portland Fire Station No. 7
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1036 SE Stark
gers_id: 800749fe-49f0-4617-94d8-3b4c18c9a45e
status: finished
publishable: true
held_reason: null
lon: -122.65503845
lat: 45.519177649999996
eave_height_m: 7.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000109
  review: pipeline/manual-review/89000109-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000109.py
model_file: models/oregon/multnomah/models-by-gers/800749fe-49f0-4617-94d8-3b4c18c9a45e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65503845
  lat: 45.519177649999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000008cf50d4ceea95ec0f3e3d47377c24640c295a24beea95ec010cf6d1d77c24640d9d77047eea95ec0861e317a6ec24640540c46dbe7a95ec02d1be7806ec24640062ae3dfe7a95ec099e08a7a77c246408cf50d4ceea95ec0f3e3d47377c24640
  bbox:
  - -122.6551695
  - 45.5189965
  - -122.6547764
  - 45.5192712
  index_anchor_offset_m: 7.44
---

# 89000109 — Portland Fire Station No. 7

1036 SE Stark, Portland, Multnomah County, Oregon.

Status **finished**. GERS `800749fe-49f0-4617-94d8-3b4c18c9a45e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000109.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint merges original + non-contributing addition (as text dimensions do); internal division at mid-width inferred from 50ft original width and addition setback inferred from photos showing east elevation exposed - division/setback line is the main uncertainty
- Skylights/ducts omitted; Overture height 4.8m matches addition only, original eave 7.6m from 2 stories+photo

## Judge / review summary

independentReview: recorded (separate agent)
