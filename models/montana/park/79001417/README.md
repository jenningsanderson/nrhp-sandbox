---
nrhp_ref: '79001417'
nrhp_refs_all:
- '79001417'
name: Northside School
state: montana
county: Park
county_slug: park
city: Livingston
address: 118 W. Chinook St.
gers_id: a5fb727e-bede-4bbc-b896-b012440f2222
status: finished
publishable: true
held_reason: null
lon: -110.56425200000001
lat: 45.66408268
eave_height_m: 7.88
total_height_m: 11.39
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001417
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Rectangle 28.2x13.8m used as-is (long axis 38deg); no text dimensions to check against,
    front orientation inferred (see gaps).
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001417.py
model_file: models/montana/park/models-by-gers/a5fb727e-bede-4bbc-b896-b012440f2222.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.56425200000001
  lat: 45.66408268
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000007cf31b261aa45bc03583537a01d54640c20f73ee1ba45bc087753e9704d546403143e38920a45bc00048b76fffd44640ea268cc11ea45bc0af55cc52fcd446407cf31b261aa45bc03583537a01d54640
  bbox:
  - -110.564486
  - 45.6639503
  - -110.564096
  - 45.6642026
  index_anchor_offset_m: 3.11
---

# 79001417 — Northside School

118 W. Chinook St., Livingston, Park County, Montana.

Status **finished**. GERS `a5fb727e-bede-4bbc-b896-b012440f2222`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001417.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- tall, rectangular-plan, 2-story structure on a daylight basement
- built of concrete block simulating rusticated stone
- low, hip-roof, whose eaves are supported by curved wooden brackets
- front facade is symmetrical
- broad door with sidelights and transoms, flanked by two massive rusticated piers
- centrally located hip dormer in the roof

## Footprint mismatch

Rectangle 28.2x13.8m used as-is (long axis 38deg); no text dimensions to check against, front orientation inferred (see gaps).

## Gaps

- Photos PDF is NPS not-digitized placeholder (p.1 viewed); TEXT-ONLY sculpt from short nomination description, no building photo seen
- Window counts not stated: front 4+4 tall windows per floor + 2 narrow upper interpreted from symmetrical facade on 28.2m front; rear/end counts inferred
- Principal facade = NW long facade inferred from W. Chinook address/north side; not confirmed by photo
- Chimney inferred (not described); dormer size/position, bracket form, blocked-window choice interpreted
- Ridge 10.55/chimney 11.39 estimated from low hip over 13.8m depth; eave 7.88 Overture kept

## Judge / review summary

_No judge/review summary recorded in index.yaml._
