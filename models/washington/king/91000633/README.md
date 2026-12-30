---
nrhp_ref: '91000633'
nrhp_refs_all:
- '91000633'
name: 1411 Fourth Avenue Building
state: washington
county: King
county_slug: king
city: Seattle
address: 1411 Fourth Ave.
gers_id: aec822d6-2b05-4ccc-8702-c4f3159be039
status: finished
publishable: true
held_reason: null
lon: -122.33631548000001
lat: 47.609350219999996
eave_height_m: 55.5
total_height_m: 57.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000633
  review: pipeline/manual-review/91000633-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint is outer square including NW light court; model is L-shaped wings with
    court empty.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check;
    independent review is a separate later pass, not claimed here). judgeSelfCheck: features=3.5, footprint=3.5,
    massing=4.0, materials=3.5, openings=3.5 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/91000633.py
model_file: models/washington/king/models-by-gers/aec822d6-2b05-4ccc-8702-c4f3159be039.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.33631548000001
  lat: 47.609350219999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d43dfc4685955ec0ce97cdd204ce4740a7d4809c8b955ec030fa658bffcd4740447a408f87955ec040e0dcbaf6cd4740c4e1163d81955ec09dbcc804fccd4740d43dfc4685955ec0ce97cdd204ce4740
  bbox:
  - -122.3366462
  - 47.6090921
  - -122.3360131
  - 47.6095222
  index_anchor_offset_m: 4.87
---

# 91000633 — 1411 Fourth Avenue Building

1411 Fourth Ave., Seattle, King County, Washington.

Status **finished**. GERS `aec822d6-2b05-4ccc-8702-c4f3159be039`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000633.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint is outer square including NW light court; model is L-shaped wings with court empty.

## Gaps

- Footprint polygon fills NW light court (mismatch); court elevations inferred plain
- Celtic/Art Deco ornament simplified to bands/panels; spire height inferred
- Unseen west/north ends inferred

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=3.5, footprint=3.5, massing=4.0, materials=3.5, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
