---
nrhp_ref: '82003722'
nrhp_refs_all:
- '82003722'
name: Macksburg Lutheran Church
state: oregon
county: Clackamas
county_slug: clackamas
city: Canby
address: 10210 S. Macksburg Rd.
gers_id: 022572d4-16b0-44ee-ad5c-248b87165a64
status: finished
publishable: true
held_reason: null
lon: -122.65690141684182
lat: 45.21345033979634
eave_height_m: 4.3
total_height_m: 14.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003722
  review: pipeline/manual-review/82003722-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 661, ''textChurchAreaM2'': 170, ''note'': ''L-shaped polygon:
    north lobe 12.7x24m contains church; south east-west block 27.5x12.8m is parsonage/other buildings,
    not modelled''}'
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003722.py
model_file: models/oregon/clackamas/models-by-gers/022572d4-16b0-44ee-ad5c-248b87165a64.gltf
index: models/oregon/clackamas/index.yaml
---

# 82003722 — Macksburg Lutheran Church

10210 S. Macksburg Rd., Canby, Clackamas County, Oregon.

Status **finished**. GERS `022572d4-16b0-44ee-ad5c-248b87165a64`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003722.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintAreaM2': 661, 'textChurchAreaM2': 170, 'note': 'L-shaped polygon: north lobe 12.7x24m contains church; south east-west block 27.5x12.8m is parsonage/other buildings, not modelled'}

## Gaps

- South block not modelled; shared polygon split/redraw still needed for clean GERS
- Belfry/spire heights photo proportions

## Judge / review summary

independentReview: recorded (separate agent)
