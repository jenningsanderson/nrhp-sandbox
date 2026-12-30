---
nrhp_ref: '95001575'
nrhp_refs_all:
- '95001575'
name: Roes Creek Campground Camptender's Cabin
state: montana
county: Glacier
county_slug: glacier
city: St. Mary
address: N of Going-to-the-Sun Rd. at St. Mary Lake, Glacier NP
gers_id: 16f3c54c-2077-40e2-9e1f-3cce7ee87a23
status: finished
publishable: true
held_reason: null
lon: -113.52114672
lat: 48.694195920000006
eave_height_m: 3.0
total_height_m: 5.23
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001575
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint 8.2x4.5m rotated rectangle fits cabin massing; only compass-label
    orientation is ambiguous (see gaps).'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95001575.py
model_file: models/montana/glacier/models-by-gers/16f3c54c-2077-40e2-9e1f-3cce7ee87a23.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.52114672
  lat: 48.694195920000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000d16f044e5b615cc078b1d58adb584840fb647be35a615cc0ba02c067da5848406161d22959615cc0191f662fdb584840a8df85ad59615cc0e3056c62dc584840d16f044e5b615cc078b1d58adb584840
  bbox:
  - -113.5211978
  - 48.6941652
  - -113.5210671
  - 48.6942256
  index_anchor_offset_m: 1.04
---

# 95001575 — Roes Creek Campground Camptender's Cabin

N of Going-to-the-Sun Rd. at St. Mary Lake, Glacier NP, St. Mary, Glacier County, Montana.

Status **finished**. GERS `16f3c54c-2077-40e2-9e1f-3cce7ee87a23`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001575.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This single-story rectangular building is constructed of logs with chopper-cut ends
- logframe gable roof surfaced with green-painted wood shingles
- porch inset at the southwest corner
- Decorative board-and-batten covers the gabled ends
- Each gable end also contains a louvered-wood attic vent
- A central stone chimney extending from the gable ridge

## Footprint mismatch

Minor: footprint 8.2x4.5m rotated rectangle fits cabin massing; only compass-label orientation is ambiguous (see gaps).

## Gaps

- Compass labels in text are ~45deg off footprint axes; SE=long facade, SW=gable end reading adopted (reconciles text with gable photo p.3, porch post at right). Photo p.1 shows inset porch at right end of long facade, model porch at SW end (left from SE) - possible flipped scan or NW-facade photo; text governed.
- NW long facade fenestration inferred (pair of windows); interior not modeled.
- Heights by photo proportion; manifest area-default total 5.8m rejected.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
