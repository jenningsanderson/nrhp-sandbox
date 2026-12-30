---
nrhp_ref: '94000885'
nrhp_refs_all:
- '94000885'
name: Flathead Wholesale Grocery
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 5 First Ave. E.
gers_id: d9961953-87c2-4880-9061-55ea7cf0a2a0
status: finished
publishable: true
held_reason: null
lon: -114.31182340000001
lat: 48.19893912
eave_height_m: 4.77
total_height_m: 7.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000885.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000885.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000885
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: OSM rectangle 34.3x14.2m at 15deg followed for main block (width matches
    text 50ft=15.2m approx) but length is ~11m short of text 150ft=45.7m; south dock platform/canopy and
    north rear addition protrude beyond the polygon (polygon is main block only). Model does not stretch
    to 45.7m; coordinator may check join/scale.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000885.py
model_file: models/montana/flathead/models-by-gers/d9961953-87c2-4880-9061-55ea7cf0a2a0.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31182340000001
  lat: 48.19893912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000078d7344af2935cc0f267d36c79194840866cc5a3f9935cc03a2009fb76194840aad216d7f8935cc0fb287ee772194840ae7a6583f1935cc0b8a349737519484078d7344af2935cc0f267d36c79194840
  bbox:
  - -114.3121118
  - 48.1988191
  - -114.3116158
  - 48.1990181
  index_anchor_offset_m: 3.66
---

# 94000885 — Flathead Wholesale Grocery

5 First Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `d9961953-87c2-4880-9061-55ea7cf0a2a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000885.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- twostory brick commercial building is laid up in American bond, with every 7th row a header row
- parapet has some minor corbel detail, and the coping is metal
- windows are one-over-one-light wooden double-hung units with brick sills and corbeled belts above each lintel row
- three small sliding sash replacement windows in the center of the south elevation, on the second floor
- in January of 1915 the building was described as a two-story structure, 50' X 150'
- rear addition is constructed of plywood and has a metal roof. It has three large bays

## Footprint mismatch

Moderate: OSM rectangle 34.3x14.2m at 15deg followed for main block (width matches text 50ft=15.2m approx) but length is ~11m short of text 150ft=45.7m; south dock platform/canopy and north rear addition protrude beyond the polygon (polygon is main block only). Model does not stretch to 45.7m; coordinator may check join/scale.

## Gaps

- Parapet height inferred from two-story warehouse proportions in photos; ML 4.77m set aside as too low.
- Painted cornice signage ('KALISPELL GROCERY COMPANY' / later 'THE LOADING DOCK') not lettered; mural shown as plain light panel, no image.
- North (rail) platform removed 1981-82 per text; not modeled. Small non-contributing shed behind not modeled.
- Rear addition bay/door positions from photo p.11; exact spacing inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
