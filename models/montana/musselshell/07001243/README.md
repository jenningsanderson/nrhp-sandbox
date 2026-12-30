---
nrhp_ref: '07001243'
nrhp_refs_all:
- '07001243'
name: Roundup Central School
state: montana
county: Musselshell
county_slug: musselshell
city: Roundup
address: 600 1st St W
gers_id: f2993d1c-39f3-4fab-a838-d9c1ddea70dc
status: finished
publishable: true
held_reason: null
lon: -108.54427196363636
lat: 46.44755853636364
eave_height_m: 6.08
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001243
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture footprint is merged whole complex (65x48m incl. 1962 addition NW,
    breezeway, 1974 annex north, gaps filled). Model is only the 1911-13 sandstone school, 41.5x15.4m
    (50ft depth from text) along footprint south edge; rest of footprint left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07001243.py
model_file: models/montana/musselshell/models-by-gers/f2993d1c-39f3-4fab-a838-d9c1ddea70dc.gltf
index: models/montana/musselshell/index.yaml
anchor:
  lon: -108.54427196363636
  lat: 46.44755853636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000899ae8f3d1225bc0d1521e824f394740e52b8194d8225bc0257f8ba94f394740f668609ad8225bc026299fd44d39474006240626dc225bc0aede97e94d39474095f5f642dc225bc0012a66ce4439474015fb7035d7225bc0123933b0443947404496163fd7225bc091c2ab9b413947409654127ece225bc0855ca96741394740f0405365ce225bc02e6e484849394740e8d03307d2225bc04ce3175e49394740899ae8f3d1225bc0d1521e824f394740
  bbox:
  - -108.5446937
  - 46.4473085
  - -108.5438474
  - 46.4477436
  index_anchor_offset_m: 8.62
---

# 07001243 — Roundup Central School

600 1st St W, Roundup, Musselshell County, Montana.

Status **finished**. GERS `f2993d1c-39f3-4fab-a838-d9c1ddea70dc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001243.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- massive, rectangular, two-story sandstone building
- tall corbelled brick chimney pierces the north (rear) slope west of center
- wood-frame bell tower, topped with a Queen Anne style flared pyramidal roof, protrudes from the south slope
- Mission-style parapet walls above the north and south entries
- wide eaves and low-slung hipped roof
- west wing (1911) of the south elevation features seven evenly-spaced three-light windows

## Footprint mismatch

MAJOR: Overture footprint is merged whole complex (65x48m incl. 1962 addition NW, breezeway, 1974 annex north, gaps filled). Model is only the 1911-13 sandstone school, 41.5x15.4m (50ft depth from text) along footprint south edge; rest of footprint left empty.

## Gaps

- TEXT ONLY: Photos PDF is NPS not-digitized placeholder (1 page viewed); no photo verification possible
- Heights estimated (eave 8.6m, ridge 11.8m, bell tower 15.0m); Overture ML 6.08m rejected as too low
- East-wing triple/single window grouping approximated from text
- 1962 brick addition, breezeway and 1974 annex NOT modeled (later additions); only 1911-13 school modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
