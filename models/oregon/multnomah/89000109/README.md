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
lon: -122.6549729
lat: 45.5191287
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
