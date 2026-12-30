---
nrhp_ref: '86002761'
nrhp_refs_all:
- '86002761'
name: IOOF Lodge
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 520 Main St.
gers_id: 75ec4ec6-350d-45da-9b2c-fb962312605e
status: finished
publishable: true
held_reason: null
lon: -115.34188878
lat: 47.59308996
eave_height_m: 5.55
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002761.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002761.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002761
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: ML footprint rectangle 12.0x9.6m used as-is, front assigned to north long
    edge by street frontage/text/photo; photo perspective suggests east depth may be longer relative to
    front than footprint shows, unverified. Overture ML height 5.55m rejected as too low for two tall
    stories plus parapet; parapet 7.3m by photo proportion.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002761.py
model_file: models/montana/sanders/models-by-gers/75ec4ec6-350d-45da-9b2c-fb962312605e.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.34188878
  lat: 47.59308996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000f84f3750e0d55cc028dd4c3bebcb47400fe555e7e2d55cc06f8912e3ebcb47403ef3284be3d55cc0c4ef0115e9cb4740f2bd75b4e0d55cc07d433c6de8cb4740f84f3750e0d55cc028dd4c3bebcb4740
  bbox:
  - -115.3419979
  - 47.5930306
  - -115.341816
  - 47.5931362
  index_anchor_offset_m: 1.55
---

# 86002761 — IOOF Lodge

520 Main St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `75ec4ec6-350d-45da-9b2c-fb962312605e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002761.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular two story brick building
- recessed entryway which split four display windows on its front (north) side, with four doublehung sash windows above
- modern casement style windows are situated in the old sills with the remaining space bricked-up above and below
- five on the east and one on the south side
- A cinder block chimney stack runs up the west side to the flat, composition roof
- header and stretcher courses form a cornice

## Footprint mismatch

Minor: ML footprint rectangle 12.0x9.6m used as-is, front assigned to north long edge by street frontage/text/photo; photo perspective suggests east depth may be longer relative to front than footprint shows, unverified. Overture ML height 5.55m rejected as too low for two tall stories plus parapet; parapet 7.3m by photo proportion.

## Gaps

- Parapet/chimney heights by photo proportion; Overture ML height rejected and flagged
- Signs modeled blank (no lettering): front blade/band and east wall sign
- Rear/west fenestration from text only (single photo is NE corner view)
- Brick colour from B/W photo + text only, estimated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
