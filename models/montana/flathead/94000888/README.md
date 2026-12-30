---
nrhp_ref: '94000888'
nrhp_refs_all:
- '94000888'
name: Graham House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 825 6th Ave. E.
gers_id: 3cfcd146-5d27-44fc-8905-dbc998432ff0
status: finished
publishable: true
held_reason: null
lon: -114.30157514285715
lat: 48.19206357142857
eave_height_m: 4.44
total_height_m: 4.91
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000888.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000888.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000888
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: OSM L-hexagon footprint (15.6x10.7m, NE notch) appears to be house only; contributing
    garage is a separate building not represented in footprint (provisional match). Model fills house
    footprint with rounded corners.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000888.py
model_file: models/montana/flathead/models-by-gers/3cfcd146-5d27-44fc-8905-dbc998432ff0.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.30157514285715
  lat: 48.19206357142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000009eefa7c64b935cc08ab0e1e99518484020b41ebe4c935cc03656629e95184840a3923a014d935cc07711a62897184840252367614f935cc08f6d1970961848401f662fdb4e935cc00ef7915b931848401b118c834b935cc049f59d5f941848409eefa7c64b935cc08ab0e1e995184840
  bbox:
  - -114.30172
  - 48.191997
  - -114.301484
  - 48.192113
  index_anchor_offset_m: 2.48
---

# 94000888 — Graham House

825 6th Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `3cfcd146-5d27-44fc-8905-dbc998432ff0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000888.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- good example of an Art Moderne-style residence
- flat roof, stucco siding, multipaned fixed and double-hung window units, rounded corners, and a front door with a round window
- large garage is also flat-roofed and has stucco siding, but the corners are not rounded
- metal sash windows that are flush with the wall plane
- garage was built at the same time as the house, in 1942

## Footprint mismatch

OSM L-hexagon footprint (15.6x10.7m, NE notch) appears to be house only; contributing garage is a separate building not represented in footprint (provisional match). Model fills house footprint with rounded corners.

## Gaps

- Second contributing building (large flat-roof stucco garage, separate in photo p.5) not in matched footprint and not modeled
- Front windows partly shrub-obscured in photos; sizes/positions inferred from pp.3,7
- Principal facade taken as full-length south face of L footprint; caption aspect directions ambiguous

## Judge / review summary

_No judge/review summary recorded in index.yaml._
