---
nrhp_ref: '98000211'
nrhp_refs_all:
- '98000211'
name: Roosevelt Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1005 SW. Park Ave.
gers_id: 75695d69-242c-4138-8506-3a1170898fcf
status: finished
publishable: true
held_reason: null
lon: -122.6825719
lat: 45.5176917
eave_height_m: 26.0
total_height_m: 26.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000211
  review: pipeline/manual-review/98000211-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98000211.py
model_file: models/oregon/multnomah/models-by-gers/75695d69-242c-4138-8506-3a1170898fcf.gltf
index: models/oregon/multnomah/index.yaml
---

# 98000211 — Roosevelt Hotel

1005 SW. Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `75695d69-242c-4138-8506-3a1170898fcf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000211.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 11.9m contradicted by 8 stories in text/photo (floors=8 agrees) - height from story count, not Overture; light court modelled as footprint notch only, court interior not volumed; sign lettering as trim strip

## Judge / review summary

independentReview: recorded (separate agent)
