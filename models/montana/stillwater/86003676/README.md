---
nrhp_ref: '86003676'
nrhp_refs_all:
- '86003676'
name: Jacobs, Michael, House
state: montana
county: Stillwater
county_slug: stillwater
city: Columbus
address: 4 W. First Avenue N
gers_id: 808eac3c-32a9-4705-8325-65494803105c
status: finished
publishable: true
held_reason: null
lon: -109.2598551
lat: 45.63981304285714
eave_height_m: 5.72
total_height_m: 8.98
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003676.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003676.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003676
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: ML polygon 12.2x18.9m rotated -10deg; main block sculpted 10.07m wide
    (south edge) x 12.8m deep + rear shed addition in local frame. North remainder of polygon treated
    as merged NW garage/rear extents and left empty. Overture heights 5.72/8.01m approx. kept as eave
    6.9/ridge 8.6m by photo.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003676.py
model_file: models/montana/stillwater/models-by-gers/808eac3c-32a9-4705-8325-65494803105c.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.2598551
  lat: 45.63981304285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000ada00ed0a2505bc08ca77922e3d146401f4b1fbaa0505bc0f12a6b9be2d146401389f83da0505bc0a20bea5be6d14640e3bca4d6a0505bc060788082e6d14640723271aba0505bc05a1135d1e7d146403054b428a2505bc03621ad31e8d14640ada00ed0a2505bc08ca77922e3d14640
  bbox:
  - -109.2599373
  - 45.639728
  - -109.2597804
  - 45.6398985
  index_anchor_offset_m: 2.2
---

# 86003676 — Jacobs, Michael, House

4 W. First Avenue N, Columbus, Stillwater County, Montana.

Status **finished**. GERS `808eac3c-32a9-4705-8325-65494803105c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003676.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story Renaissance Revival building
- constructed with locally-quarried sandstone
- hipped roof with semicircular imported red tiles
- large pavilion with curvilinear parapet
- porch supported by stone Corinthian columns
- carved lion's head functions as downspout

## Footprint mismatch

Moderate: ML polygon 12.2x18.9m rotated -10deg; main block sculpted 10.07m wide (south edge) x 12.8m deep + rear shed addition in local frame. North remainder of polygon treated as merged NW garage/rear extents and left empty. Overture heights 5.72/8.01m approx. kept as eave 6.9/ridge 8.6m by photo.

## Gaps

- Carved ornament (lion head, cartouche, floriated medallion, Corinthian capitals) suggested with discs/blocks, not literal carving.
- Rear addition dimensions inferred; NW garage (contributing, separate) excluded.
- Sandstone/red-tile colors from text (photos B/W); heights by photo proportion.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
