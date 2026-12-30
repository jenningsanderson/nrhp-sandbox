---
nrhp_ref: '92000244'
nrhp_refs_all:
- '92000244'
name: Potomac School
state: montana
county: Missoula
county_slug: missoula
city: Potomac
address: 220 Potomac Rd.
gers_id: d6808904-605c-490e-baec-30d6f8f710fb
status: finished
publishable: true
held_reason: null
lon: -113.57960036666667
lat: 46.88158213333333
eave_height_m: 6.4
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000244
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM footprint main+1991 east addition bump fits well; west edge straight
    with no tower bump, so tower front at footprint edge and west wing planes inset 1.55m. North side-entrance
    projection extends ~1.2m beyond straight north footprint edge per text/photo.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92000244.py
model_file: models/montana/missoula/models-by-gers/d6808904-605c-490e-baec-30d6f8f710fb.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.57960036666667
  lat: 46.88158213333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000657506a117655cc078279f1edb704740e0e302861b655cc013ec6415db704740b0485d7c1b655cc06403e962d37047401277ab9d17655cc0c93e236cd37047409b159ba017655cc00a0ed4ced5704740484b8a3416655cc05d0c2fd2d570474066a9503816655cc067dc8ab3d87047401277ab9d17655cc014de2fb0d8704740657506a117655cc078279f1edb704740
  bbox:
  - -113.5798049
  - 46.881451
  - -113.5794803
  - 46.881687
  index_anchor_offset_m: 3.51
---

# 92000244 — Potomac School

220 Potomac Rd., Potomac, Missoula County, Montana.

Status **finished**. GERS `d6808904-605c-490e-baec-30d6f8f710fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000244.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- raised 1-1/2-story, brick school building
- gently-pitched hipped roof, wide eaves
- A central tower with a steeple dominates the primary facade
- five windows are grouped on the first story, above groups of three on the basement level
- hip-roofed tower is capped by a square belfry
- capped by a steep, pyramidal roof with a slender metal finial capped by a metal knob

## Footprint mismatch

Minor: OSM footprint main+1991 east addition bump fits well; west edge straight with no tower bump, so tower front at footprint edge and west wing planes inset 1.55m. North side-entrance projection extends ~1.2m beyond straight north footprint edge per text/photo.

## Gaps

- East dormers inferred echo of west; fire escape at north dormer omitted (modern)
- Segmental arches approximated as round arches; multilight sash patterns simplified
- Small gabled shed south of school not modeled (separate building)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
