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
lon: -123.32658813999998
lat: 42.43769666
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
anchor:
  lon: -123.32658813999998
  lat: 42.43769666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cc90cfd0e4d45ec0782ba62d09384540b3733f4ce7d45ec0addc0bcc0a3845408830d9d3e9d45ec0b114c95702384540d7edfd57e7d45ec07d6363b900384540cc90cfd0e4d45ec0782ba62d09384540
  bbox:
  - -123.3267717
  - 42.4375221
  - -123.3264658
  - 42.4378295
  index_anchor_offset_m: 3.41
---

# 05000640 — Rogue Theatre

143 SE "H" St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `ba5444fd-ce67-4a6d-abf9-b32a2e904b1f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000640.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Sign lettering represented as coloured letter column (no text geometry/neon tubes); marquee underside lighting omitted; eave 9.2m estimated from 2-story auditorium+photo (Overture height null), sign total 19.25m from photo proportion

## Judge / review summary

independentReview: recorded (separate agent)
