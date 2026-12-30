---
nrhp_ref: '91000740'
nrhp_refs_all:
- '91000740'
name: Foust, Perry, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 401 Mission St.
gers_id: 4180d7b2-b5b8-4d4d-9154-798db10104c9
status: finished
publishable: true
held_reason: null
lon: -114.09667265555557
lat: 46.50854354444445
eave_height_m: 2.94
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000740
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: OSM polygon (10.0x7.5m, east protrusion with SE notch) followed; east protrusion
    interpreted as porch (south) + north-wing east face (north) aligned at x=5.2 per photo, so porch is
    full width of core front but narrower than whole house width. Provisional/low-confidence join in manifest.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000740.py
model_file: models/montana/ravalli/models-by-gers/4180d7b2-b5b8-4d4d-9154-798db10104c9.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09667265555557
  lat: 46.50854354444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000eed7f8a72f865cc03b94fce31841474093e57f4d31865cc053d6cadf184147400b47904a31865cc036afeaac164147402966738b2f865cc01e6d1cb116414740f4c5de8b2f865cc065bdbd10174147406598c9262f865cc08f3c6b12174147405977e2282f865cc0ffa95db81841474023788da72f865cc0d62ab0b618414740eed7f8a72f865cc03b94fce318414740
  bbox:
  - -114.0967592
  - 46.5085045
  - -114.0966279
  - 46.5085721
  index_anchor_offset_m: 1.61
---

# 91000740 — Foust, Perry, House

401 Mission St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `4180d7b2-b5b8-4d4d-9154-798db10104c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000740.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-story, low hip-roofed cottage with a rather irregular foot print
- full width front porch with chamfered support posts and a spindle frieze spans the primary elevation, which faces east toward Mission Street
- roof is covered with composition shingles and the house is sided with clapboard
- rubble stone foundation and has a central brick chimney
- wing to the north of the house is part of the original design
- windows throughout the house are wooden 2-over-2 double-hung sash

## Footprint mismatch

Minor: OSM polygon (10.0x7.5m, east protrusion with SE notch) followed; east protrusion interpreted as porch (south) + north-wing east face (north) aligned at x=5.2 per photo, so porch is full width of core front but narrower than whole house width. Provisional/low-confidence join in manifest.

## Gaps

- Only east elevation photographed; west/rear fenestration inferred from text (rear 1/1 windows, enclosed glass porch, gable rear addition).
- Stained-glass panel shown as dark glazed upper sash; no color/pattern sourced.
- Match confidence low/provisional in manifest; footprint form fits text/photo but join should be re-checked by coordinator.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
