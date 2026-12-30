---
nrhp_ref: '86002784'
nrhp_refs_all:
- '86002784'
name: Preston House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 205 Ferry St.
gers_id: 9d9532b6-6b6f-4e00-be06-32d4bec0eb96
status: finished
publishable: true
held_reason: null
lon: -115.34264060000001
lat: 47.59559238
eave_height_m: 4.19
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002784
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: footprint rectangle (14.2x7.6m) contains main block, enclosed porch, south
    bay and west rear addition as modeled; internal split is interpretation of text+photo.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002784.py
model_file: models/montana/sanders/models-by-gers/9d9532b6-6b6f-4e00-be06-32d4bec0eb96.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.34264060000001
  lat: 47.59559238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000cde1ff33efd55cc0ffd2fdf73bcc4740b1bdbb3aecd55cc04729d7ca3acc4740643a19c1ebd55cc07c9285f93ccc4740805e5dbaeed55cc0343cac263ecc4740cde1ff33efd55cc0ffd2fdf73bcc4740
  bbox:
  - -115.3427248
  - 47.5955442
  - -115.3425143
  - 47.5956467
  index_anchor_offset_m: 1.62
---

# 86002784 — Preston House

205 Ferry St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `9d9532b6-6b6f-4e00-be06-32d4bec0eb96`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002784.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- A one-story house with an asbestos covered dual gabled roof
- diamond and scalloped shaped wood tiles forming an imbrication at the gable points
- front has an enclosed porch that once had been open, a door with sidelights
- south side features two screen windows off the enclosed porch, a window bay of 3 doublehung windows
- west side (rear) ... covered by a hipped roof off the N-S gable and is probably an addition
- north side of the house has three doublehung windows

## Footprint mismatch

Minor: footprint rectangle (14.2x7.6m) contains main block, enclosed porch, south bay and west rear addition as modeled; internal split is interpretation of text+photo.

## Gaps

- Exact porch/bay dimensions estimated from photo; footprint 14.2x7.6m includes porch+rear addition as modeled
- Imbrication suggested by dark gable + rows, not individual diamond/scallop tiles
- Retaining walls / raised lot not modeled (terrain)
- Eave 3.75m inferred; ridge 6.07m from Overture total, chimney cap 6.6m

## Judge / review summary

_No judge/review summary recorded in index.yaml._
