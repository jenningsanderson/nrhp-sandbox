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
lon: -122.68267822222222
lat: 45.51773246666667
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
anchor:
  lon: -122.68267822222222
  lat: 45.51773246666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000002ea7a90ab2ab5ec03509de9046c246408146448cb2ab5ec077267ed646c24640c896e5ebb2ab5ec07155d97745c24640995a0064b2ab5ec0487a072e45c24640107459f1b2ab5ec0ba3b212a43c246400d874ac8acab5ec08662e1da3fc246408461c092abab5ec066ad574744c2464064eb19c2b1ab5ec0ed84f29947c246402ea7a90ab2ab5ec03509de9046c24640
  bbox:
  - -122.6827968
  - 45.5175737
  - -122.682347
  - 45.5178101
  index_anchor_offset_m: 9.44
---

# 98000211 — Roosevelt Hotel

1005 SW. Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `75695d69-242c-4138-8506-3a1170898fcf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000211.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 11.9m contradicted by 8 stories in text/photo (floors=8 agrees) - height from story count, not Overture; light court modelled as footprint notch only, court interior not volumed; sign lettering as trim strip

## Judge / review summary

independentReview: recorded (separate agent)
