---
nrhp_ref: '95000383'
nrhp_refs_all:
- '95000383'
name: Winnett School
state: montana
county: Petroleum
county_slug: petroleum
city: Winnett
address: Jct. of Moulton Ave. and Rowley St.
gers_id: 824b82be-4065-4f3a-ae2c-4f17d702096a
status: finished
publishable: true
held_reason: null
lon: -108.35393031999999
lat: 47.003523359999996
eave_height_m: 3.35
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000383
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is 25.3m E-W x 12.5m N-S, but nomination text and photos
    (north entrance short end, long east/west elevations, south gym end) prove the long axis runs N-S.
    Dimensions transposed: modeled 12.5m wide x 25.3m long, centered on footprint.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95000383.py
model_file: models/montana/petroleum/models-by-gers/824b82be-4065-4f3a-ae2c-4f17d702096a.gltf
index: models/montana/petroleum/index.yaml
anchor:
  lon: -108.35393031999999
  lat: 47.003523359999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000111b2c9ca4165bc0f4a78dea74804740eaa2320faa165bc02f641af27480474073412212aa165bc01f7b6242718047409ab91b9fa4165bc0e4bed53a71804740111b2c9ca4165bc0f4a78dea74804740
  bbox:
  - -108.3541303
  - 47.0034555
  - -108.353797
  - 47.0035689
  index_anchor_offset_m: 2.81
---

# 95000383 — Winnett School

Jct. of Moulton Ave. and Rowley St., Winnett, Petroleum County, Montana.

Status **finished**. GERS `824b82be-4065-4f3a-ae2c-4f17d702096a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000383.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- hip-roofed, one-story school building combining Craftsman and Mission style influences
- projecting entry capped with a curvilinear pediment and round arched openings
- Tall, multipaned windows in singles and pairs banded the east and west elevations
- gently pitched hipped roof was extended to cover the addition
- new entrance/lobby was constructed on the west
- infilling lower portions of window openings in the gymnasium east wall with cinderblocks

## Footprint mismatch

MAJOR: Overture footprint is 25.3m E-W x 12.5m N-S, but nomination text and photos (north entrance short end, long east/west elevations, south gym end) prove the long axis runs N-S. Dimensions transposed: modeled 12.5m wide x 25.3m long, centered on footprint.

## Gaps

- Heights by photo proportion (Overture ML 3.35m rejected as incompatible with daylight basement + 12ft ceilings)
- Exact classroom window count per elevation read from boarded-up photos; counts approximate
- Planned third (south) unit never built — correctly absent

## Judge / review summary

_No judge/review summary recorded in index.yaml._
