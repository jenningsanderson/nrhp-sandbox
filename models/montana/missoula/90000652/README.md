---
nrhp_ref: '90000652'
nrhp_refs_all:
- '90000652'
name: Atlantic Hotel
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 519 N. Higgins Ave.
gers_id: ee1179e2-46b1-4780-b5de-178cc416f9a6
status: finished
publishable: true
held_reason: null
lon: -113.99282868333334
lat: 46.874734466666666
eave_height_m: 9.0
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000652.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000652.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000652
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture rotated rectangle 33.3x9.3m fits 5 front / 9 side bays and stepped
    parapet; north-wall jog in polygon not modeled as a jog. Rear one-story addition + roof porch extend
    ~1.8m beyond rear footprint face. Manifest class-default height 9.0m rejected as low for 3 tall stories;
    cornice 10.6/battlements 11.9 by photo proportion vs 9.3m front width.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000652.py
model_file: models/montana/missoula/models-by-gers/ee1179e2-46b1-4780-b5de-178cc416f9a6.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99282868333334
  lat: 46.874734466666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000600000001964b998a7f5cc0990b0165f86f47407073cf5f8d7f5cc0a40fa7ddf96f47401c72d8228e7f5cc0704ad466f76f474073fedc86877f5cc0f4f2e093f36f4740cd1bcccb867f5cc017a9e628f66f474001964b998a7f5cc0990b0165f86f4740
  bbox:
  - -113.9930503
  - 46.8746209
  - -113.9926023
  - 46.8748128
  index_anchor_offset_m: 1.76
---

# 90000652 — Atlantic Hotel

519 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `ee1179e2-46b1-4780-b5de-178cc416f9a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000652.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story, rectangular, brick commercial building
- stepped parapet with battlements, corner pilasters, dentilated metal cornice, five front bays, nine side bays
- front facade is high-fire brick and the sides and the rear of the building are low-fire brick
- projecting front cornice is molded metal with dentilation and pressed metal patterned ornamentation in the frieze
- elaborate raised header belt ornamentation above the windows
- Inset, corbelled horizontal brick panels separate the first and second floors and are painted white

## Footprint mismatch

Minor: Overture rotated rectangle 33.3x9.3m fits 5 front / 9 side bays and stepped parapet; north-wall jog in polygon not modeled as a jog. Rear one-story addition + roof porch extend ~1.8m beyond rear footprint face. Manifest class-default height 9.0m rejected as low for 3 tall stories; cornice 10.6/battlements 11.9 by photo proportion vs 9.3m front width.

## Gaps

- Painted sign lettering not modeled (blank sign panels only); no photo textures
- Front pale color inferred from B/W photo + high-fire vs low-fire brick text; exact hue unknown
- North-side ground fenestration partly inferred; photo p.1 shows north side, p.3 south side
- Raised header ornament simplified to stepped bands

## Judge / review summary

_No judge/review summary recorded in index.yaml._
