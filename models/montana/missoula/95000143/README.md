---
nrhp_ref: '95000143'
nrhp_refs_all:
- '95000143'
name: Gleim Building II
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 255--257 W. Front St.
gers_id: d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3
status: finished
publishable: true
held_reason: null
lon: -113.9978978
lat: 46.87121883636364
eave_height_m: 9.0
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000143
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture polygon merges Gleim with neighbours (18.6m-wide NE rectangle plus
    SW arm). Gleim sculpted as NW 9.5m-wide portion, front on NE polygon edge, 18.4m deep; SE and SW-arm
    portions left empty. Which half is Gleim is inferred from rear-addition alignment - placement approximate
    pending corrected footprint/match (manifest confidence low/provisional).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95000143.py
model_file: models/montana/missoula/models-by-gers/d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9978978
  lat: 46.87121883636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000adf2a908dc7f5cc04cf09760826f4740d8abd914d97f5cc03ec0a442866f4740c50666e0db7f5cc02486d3388a6f4740be99e2bbde7f5cc080af3264866f47407c4b9418df7f5cc09e6cb9e9856f474075caa31be17f5cc010768a55836f474099ebd918e07f5cc0d5ed47e5816f4740ed3488c5de7f5cc0220f8ea3836f474077f0b84ddd7f5cc01d588e90816f47409bf749ffdc7f5cc0e211cb1c816f4740adf2a908dc7f5cc04cf09760826f4740
  bbox:
  - -113.9981145
  - 46.8711277
  - -113.9976246
  - 46.8714057
  index_anchor_offset_m: 3.13
---

# 95000143 — Gleim Building II

255--257 W. Front St., Missoula, Missoula County, Montana.

Status **finished**. GERS `d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000143.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, rectangular, stretcher bond brick, vernacular commercial building with two bays, flat front roof, and side, stepped parapets, arched windows, double-front entryway, elaborate brick cornice
- cornice consists of three corbelled bands above a sawtooth-header band, enclosed at the corners by vertical five-foot brick pilasters
- second story has four wood-frame windows set in two bays of two windows each
- first floor remodeled with rough-cut vertical board and batten siding; double entryways each a centered wood door flanked by plate glass windows
- rear lower level has two windows flanking a centered metal garage door; sides stepped toward the rear on the old river-channel slope

## Footprint mismatch

MAJOR: Overture polygon merges Gleim with neighbours (18.6m-wide NE rectangle plus SW arm). Gleim sculpted as NW 9.5m-wide portion, front on NE polygon edge, 18.4m deep; SE and SW-arm portions left empty. Which half is Gleim is inferred from rear-addition alignment - placement approximate pending corrected footprint/match (manifest confidence low/provisional).

## Gaps

- Footprint merged with neighbours - see footprintMismatch; NW-half placement inferred
- Datum is street level; daylight basement extends to -2.8m at rear (slope) and will be buried on flat-terrain map
- Segmental-arch window heads simplified to rectangular sash; sawtooth cornice band as dentil row
- Side window count/positions inferred from text + rear photos; front paint (white upper/dark boards) from photo p.1

## Judge / review summary

_No judge/review summary recorded in index.yaml._
