---
nrhp_ref: '05000640'
nrhp_refs_all:
- '05000640'
name: Rogue Theatre
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 143 SE "H" St.
gers_id: ba5444fd-ce67-4a6d-abf9-b32a2e904b1f
status: finished
publishable: true
held_reason: null
lon: -123.3266187
lat: 42.4376758
eave_height_m: 9.2
total_height_m: 19.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000640
  review: pipeline/manual-review/05000640-REVIEW.md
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
source_script: pipeline/manual/05000640.py
model_file: models/oregon/josephine/models-by-gers/ba5444fd-ce67-4a6d-abf9-b32a2e904b1f.gltf
index: models/oregon/josephine/index.yaml
---

# 05000640 — Rogue Theatre

143 SE "H" St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `ba5444fd-ce67-4a6d-abf9-b32a2e904b1f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000640.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Sign lettering represented as coloured letter column (no text geometry/neon tubes); marquee underside lighting omitted; eave 9.2m estimated from 2-story auditorium+photo (Overture height null), sign total 19.25m from photo proportion

## Judge / review summary

independentReview: recorded (separate agent)
