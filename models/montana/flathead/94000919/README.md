---
nrhp_ref: '94000919'
nrhp_refs_all:
- '94000919'
name: Waggener & Campbell Funeral Home
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 228 2nd St. W.
gers_id: f7734276-1175-4723-9594-1310f144b370
status: finished
publishable: true
held_reason: null
lon: -114.31642143076922
lat: 48.19597023846154
eave_height_m: 8.19
total_height_m: 9.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000919.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000919.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000919
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon is a 49x43m merged block complex, not the 37x50ft (11.3x15.2m)
    funeral home. Model is the funeral home only (plus attached dark east wing visible in photos), front
    along the polygon north frontage in its western third, grid-rotated ~14deg; exact placement within
    merged polygon inferred.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000919.py
model_file: models/montana/flathead/models-by-gers/f7734276-1175-4723-9594-1310f144b370.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31642143076922
  lat: 48.19597023846154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d000000d4a93ccb3d945cc0682096cd1c194840caf6c6b546945cc0829ce6d319194840e29af16c45945cc0569286641219484030f31dfc44945cc09340de0610194840efdbb52943945cc08cf337a1101948404f571c7343945cc0cdae7b2b12194840c269c18b3e945cc0971fb8ca1319484081632a583e945cc0bb29e5b51219484099d942eb3c945cc073edb02e13194840b177352f3d945cc0c6b7c19a14194840b8c777ce3b945cc096bd5b0f15194840e700c11c3d945cc086af0a2f1c194840d4a93ccb3d945cc0682096cd1c194840
  bbox:
  - -114.3168158
  - 48.1958016
  - -114.3161503
  - 48.1961915
  index_anchor_offset_m: 7.89
---

# 94000919 — Waggener & Campbell Funeral Home

228 2nd St. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `f7734276-1175-4723-9594-1310f144b370`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000919.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The two-story brick Waggener & Campbell Funeral Home was built by Kalispell contractor Caesar Haverlandt in 1913
- corbeled bricks below the cornice, a corbeled brick chimney, and four rows of header bricks above and below the double-hung windows
- The building is 37 by 50 feet
- The storefront display windows have been modified since World War II

## Footprint mismatch

MAJOR: Overture polygon is a 49x43m merged block complex, not the 37x50ft (11.3x15.2m) funeral home. Model is the funeral home only (plus attached dark east wing visible in photos), front along the polygon north frontage in its western third, grid-rotated ~14deg; exact placement within merged polygon inferred.

## Gaps

- Exact placement within merged 49x43m polygon inferred from north frontage/grid; join needs review
- Attached dark east addition/garage wing dated unknown; modeled as secondary mass from photos, not part of 1913 design
- Rear fenestration partly inferred from pp.7,9,11; skylights not modeled
- Brick colour estimated from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
