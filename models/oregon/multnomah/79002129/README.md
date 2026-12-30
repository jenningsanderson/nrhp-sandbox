---
nrhp_ref: '79002129'
nrhp_refs_all:
- '79002129'
name: Central Building, Public Library
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 801 SW 10th Ave.
gers_id: a3485b8c-af2c-45da-a822-933b040c2ba4
status: finished
publishable: true
held_reason: null
lon: -122.68310405555556
lat: 45.51915632222222
eave_height_m: 16.6
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002129
  review: pipeline/manual-review/79002129-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 53x48m/2588m2 vs text 150x178ft (45.7x54.3m/2480m2) rotated block; fit
    good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002129.py
model_file: models/oregon/multnomah/models-by-gers/a3485b8c-af2c-45da-a822-933b040c2ba4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68310405555556
  lat: 45.51915632222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000dabcbbdfb2ab5ec0872de2e077c246401ce67052bdab5ec07e2ab8697dc24640f8938cf7beab5ec0f3b5c24f77c246402cb81ff0c0ab5ec073db190170c24640ea8e6a7db6ab5ec07cde43786ac24640b5673b4bb5ab5ec01b683ee76ec24640af93fab2b4ab5ec0610ecc1b71c246405c227255b4ab5ec07e213f7672c24640dabcbbdfb2ab5ec0872de2e077c24640
  bbox:
  - -122.683651
  - 45.5188742
  - -122.6827926
  - 45.5194523
  index_anchor_offset_m: 8.89
---

# 79002129 — Central Building, Public Library

801 SW 10th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a3485b8c-af2c-45da-a822-933b040c2ba4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002129.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 53x48m/2588m2 vs text 150x178ft (45.7x54.3m/2480m2) rotated block; fit good.

## Gaps

- Bay counts from photos approx (9 east / 11 sides); inscription frieze not modelled; height vs Overture 21.3m - parapet modelled 18.6m from photo proportions

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
