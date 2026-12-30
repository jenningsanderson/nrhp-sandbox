---
nrhp_ref: '100004277'
nrhp_refs_all:
- '100004277'
- '82000597'
name: Stillwater County Courthouse
state: montana
county: Stillwater
county_slug: stillwater
city: Columbus
address: 400 East 3rd Ave. North
gers_id: fa0c2d6d-f0c9-4a25-b19a-8b9430468138
status: finished
publishable: true
held_reason: null
lon: -109.25364551818183
lat: 45.64097030909091
eave_height_m: 6.22
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004277
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint dimensions match text (26.91m wide = 88ft; 18.1m deep + 1.94m portico
    = 20.0m = 66ft) but the OSM portico notch is offset ~2.2m east of centre (u 11.7-19.7) versus the
    symmetric facade in text/photos; model centres the portico and entry steps extend south beyond the
    footprint.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004277.py
model_file: models/montana/stillwater/models-by-gers/fa0c2d6d-f0c9-4a25-b19a-8b9430468138.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.25364551818183
  lat: 45.64097030909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000ed365e703c505bc0b71cf9cd0ed246404b395fec3d505bc07541d8840fd24640b600231e3f505bc0e30973710ad246402e6b07c83c505bc031934d5e09d24640705a95e93c505bc0f01989d008d24640c4471f4e3b505bc08bf8f31208d24640d656ec2f3b505bc01338239408d24640060fd3be39505bc00e4dd9e907d2464013a91f8a38505bc0823d810b0dd24640d1feac9e38505bc064f6c3190dd24640ed365e703c505bc0b71cf9cd0ed24640
  bbox:
  - -109.2538524
  - 45.6408665
  - -109.2534509
  - 45.6410986
  index_anchor_offset_m: 1.52
---

# 100004277 — Stillwater County Courthouse

400 East 3rd Ave. North, Columbus, Stillwater County, Montana.

Status **finished**. GERS `fa0c2d6d-f0c9-4a25-b19a-8b9430468138`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004277.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- four-story masonry Stillwater County Courthouse
- It is 66 by 88 feet
- two-story entry portico, two Ionic stone columns
- stone-clad portico extension capped with pediment
- brick parapet/attic level conceals the flat roof
- iron spot face brick ranging in color from cream to a dark orange

## Footprint mismatch

Footprint dimensions match text (26.91m wide = 88ft; 18.1m deep + 1.94m portico = 20.0m = 66ft) but the OSM portico notch is offset ~2.2m east of centre (u 11.7-19.7) versus the symmetric facade in text/photos; model centres the portico and entry steps extend south beyond the footprint.

## Gaps

- Photos PDF absent (endpoint returns placeholder PNG, fetched once sequentially); photos viewed are those embedded in nomination Text PDF pp.50-60,65-70
- Heights by photo proportion/floor stack (cornice 10.7m, parapet 13.6m, pediment 14.6m); Overture ML height 6.22m rejected, about half the four-story height
- Sheriff's Annex (1980) and 1913 jail north of courthouse not modeled (separate resources, not in footprint)
- STILLWATER frieze lettering and carved entry frieze not modeled as text/geometry; shields suggested by discs
- Replacement aluminum window configurations simplified to punched openings with stone trim

## Judge / review summary

_No judge/review summary recorded in index.yaml._
