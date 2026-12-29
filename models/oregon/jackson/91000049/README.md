---
nrhp_ref: '91000049'
nrhp_refs_all:
- '91000049'
name: Reames, Alfred Evan, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 816 W. Tenth St.
gers_id: bc1e02be-6b2f-4019-acef-7edbd7726792
status: held
publishable: false
held_reason: Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent
  mass/lot structures, needs rematch/split
lon: -122.8799411
lat: 42.3216163
eave_height_m: 4.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000049
  review: pipeline/manual-review/91000049-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent
    mass/lot structures, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/91000049.py
model_file: models/oregon/jackson/models-by-gers/bc1e02be-6b2f-4019-acef-7edbd7726792.gltf
index: models/oregon/jackson/index.yaml
---

# 91000049 — Reames, Alfred Evan, House

816 W. Tenth St., Medford, Jackson County, Oregon.

Status **held** — held: Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent mass/lot structures, needs rematch/split. GERS `bc1e02be-6b2f-4019-acef-7edbd7726792`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000049.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)
