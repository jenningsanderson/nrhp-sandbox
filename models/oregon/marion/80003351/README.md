---
nrhp_ref: '80003351'
nrhp_refs_all:
- '80003351'
name: Gill, J. K., Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 356 State St.
gers_id: 07899b04-5271-4f15-83d7-1b2187bbacf7
status: held
publishable: false
held_reason: Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining
  Adolph Block/rear mass, needs rematch/split
lon: -123.0397451
lat: 44.9398764
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003351
  review: pipeline/manual-review/80003351-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining
    Adolph Block/rear mass, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-adjacent
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/80003351.py
model_file: models/oregon/marion/models-by-gers/07899b04-5271-4f15-83d7-1b2187bbacf7.gltf
index: models/oregon/marion/index.yaml
---

# 80003351 — Gill, J. K., Building

356 State St., Salem, Marion County, Oregon.

Status **held** — held: Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining Adolph Block/rear mass, needs rematch/split. GERS `07899b04-5271-4f15-83d7-1b2187bbacf7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003351.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-adjacent

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)
