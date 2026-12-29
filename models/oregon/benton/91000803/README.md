---
nrhp_ref: '91000803'
nrhp_refs_all:
- '91000803'
name: Soap Creek School
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 37465 Soap Creek Rd.
gers_id: 6901739b-34ef-4f5c-a2b3-1d51c4f54bf6
status: held
publishable: false
held_reason: footprint hexagon merges school+porches+woodshed, 2.5x true area; rematch to school-only
  footprint
lon: -123.2796655
lat: 44.6603484
eave_height_m: 3.35
total_height_m: 6.800000000000001
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000803.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000803.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000803
  review: pipeline/manual-review/91000803-REVIEW.md
quality:
  verdict: held
  held_reason: footprint hexagon merges school+porches+woodshed, 2.5x true area; rematch to school-only
    footprint
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: queue area 120m2 vs text school 8.6x5.5=47m2 excl porches
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD for footprint rematch (machine-readable held flag set).
    | Verdict: HELD preserved for footprint rematch. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000803.py
model_file: models/oregon/benton/models-by-gers/6901739b-34ef-4f5c-a2b3-1d51c4f54bf6.gltf
index: models/oregon/benton/index.yaml
---

# 91000803 — Soap Creek School

37465 Soap Creek Rd., Corvallis, Benton County, Oregon.

Status **held** — held: footprint hexagon merges school+porches+woodshed, 2.5x true area; rematch to school-only footprint. GERS `6901739b-34ef-4f5c-a2b3-1d51c4f54bf6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000803.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

queue area 120m2 vs text school 8.6x5.5=47m2 excl porches

## Gaps

- HELD: queue footprint 18.5x13.1m hexagon 120m2 merges school+porches+woodshed (~2.5x true 47m2); school modelled at text dimensions at footprint centroid, not footprint-shaped
- Detached woodshed/outhouses (contributing) not modelled - single GERS packet is school only
- Eave/ridge from 10'3 interior ceiling + photo proportion

## Judge / review summary

Review verdicts: Verdict: HELD for footprint rematch (machine-readable held flag set). | Verdict: HELD preserved for footprint rematch. independentReview: recorded (separate agent)
