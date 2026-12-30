---
nrhp_ref: '96001604'
nrhp_refs_all:
- '96001604'
name: Methodist Church of Alberton
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: 802 Railroad St.
gers_id: 6046420e-d4bb-45be-8b9f-af18988deec9
status: finished
publishable: true
held_reason: null
lon: -114.47458300000001
lat: 47.00242282
eave_height_m: 4.16
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001604
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 8.9x14.2m used as-is, front NE short end, tower offset to NW side behind
    front gable per photos (text 'northeast corner' ambiguous). Porch/lean-to/rear shed project beyond
    footprint. Eave 4.3 near ML 4.16; ridge 7.4 and belfry cap 10.4 by photo - manifest total 8.38 rejected
    for tower.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/96001604.py
model_file: models/montana/mineral/models-by-gers/6046420e-d4bb-45be-8b9f-af18988deec9.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.47458300000001
  lat: 47.00242282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000002967de605e9e5cc0a110018750804740bd659824609e5cc09b4d918d51804740458b225a619e5cc0913bb6af4d804740b18c68965f9e5cc097fe25a94c8047402967de605e9e5cc0a110018750804740
  bbox:
  - -114.4746919
  - 47.0023395
  - -114.4745104
  - 47.0024888
  index_anchor_offset_m: 1.68
---

# 96001604 — Methodist Church of Alberton

802 Railroad St., Alberton, Mineral County, Montana.

Status **finished**. GERS `6046420e-d4bb-45be-8b9f-af18988deec9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001604.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story gable-fronted building
- central entrance in the gable front and a square tower above the front, northeast corner
- entrance is sheltered by a gable overdoor, with posts and solid railing on a concrete stoop
- clad with beveled clapboard and illuminated with regularly-spaced double-hung windows with orange translucent glass
- foundation is of cinderblock and houses 6-light casement windows
- roof is a moderate gable, covered with corrugated metal roofing

## Footprint mismatch

Footprint 8.9x14.2m used as-is, front NE short end, tower offset to NW side behind front gable per photos (text 'northeast corner' ambiguous). Porch/lean-to/rear shed project beyond footprint. Eave 4.3 near ML 4.16; ridge 7.4 and belfry cap 10.4 by photo - manifest total 8.38 rejected for tower.

## Gaps

- Belfry height by photo proportion; no measured height in text.
- Lean-to/slatted strip along NW side from photo only (not in text); function unknown.
- SE side windows assumed mirror of NW (regularly-spaced per text); rear shed fenestration inferred.
- Cross size/position from photo; not mentioned in text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
