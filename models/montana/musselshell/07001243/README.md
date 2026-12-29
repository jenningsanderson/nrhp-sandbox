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
lon: -108.5442705
lat: 46.4474806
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
