---
nrhp_ref: '93000927'
nrhp_refs_all:
- '93000927'
name: Broadway Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 10 NW. Broadway
gers_id: 267d70c7-8917-4ac1-8caa-44e1219804ae
status: finished
publishable: true
held_reason: null
lon: -122.6771314
lat: 45.5232675
eave_height_m: 13.5
total_height_m: 14.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000927
  review: pipeline/manual-review/93000927-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 27.7x30.3m matches 90x100ft; solid footprint vs U-plan lightwell flagged
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000927.py
model_file: models/oregon/multnomah/models-by-gers/267d70c7-8917-4ac1-8caa-44e1219804ae.gltf
index: models/oregon/multnomah/index.yaml
---

# 93000927 — Broadway Hotel

10 NW. Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `267d70c7-8917-4ac1-8caa-44e1219804ae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000927.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 27.7x30.3m matches 90x100ft; solid footprint vs U-plan lightwell flagged

## Gaps

- Render1 fix: AZ to west/south fronts, flat-roof fan replaced with slab (read as open courtyard); U lightwell interior not modeled (footprint solid); capital swags/medallions/dentils simplified to bands/pilasters
- Roof sign in historic photos not modeled

## Judge / review summary

independentReview: recorded (separate agent)
