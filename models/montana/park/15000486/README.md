---
nrhp_ref: '15000486'
nrhp_refs_all:
- '15000486'
name: Gardiner Jail
state: montana
county: Park
county_slug: park
city: Gardiner
address: 2nd St.
gers_id: a1fdcee8-6bdb-43ac-a526-7d1b37209c32
status: finished
publishable: true
held_reason: null
lon: -110.70586356000001
lat: 45.03179854
eave_height_m: 2.68
total_height_m: 4.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000486
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint 8.9x6.1 m vs text 8.23x5.79 m (27x19 ft) — slight ML oversize;
    text dimensions sculpted centered in footprint frame (long axis WNW-ESE, east front = short end per
    text).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/15000486.py
model_file: models/montana/park/models-by-gers/a1fdcee8-6bdb-43ac-a526-7d1b37209c32.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.70586356000001
  lat: 45.03179854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000370994032cad5bc0801134661284464066e31cd02dad5bc02cf933171384464048f883262ead5bc02199695611844640191efb592cad5bc075b169a510844640370994032cad5bc08011346612844640
  bbox:
  - -110.7059418
  - 45.031758
  - -110.7058114
  - 45.0318326
  index_anchor_offset_m: 1.09
---

# 15000486 — Gardiner Jail

2nd St., Gardiner, Park County, Montana.

Status **finished**. GERS `a1fdcee8-6bdb-43ac-a526-7d1b37209c32`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000486.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story rusticated rock-faced sandstone building that measures 19 feet north-south by 27 feet east-west
- second stone course above ground level projects slightly outward similar to a water table
- stone course beneath the roofline also projects outward
- roof is a full hip with an overhang of 16 inches
- Both the north and south walls hold two windows each
- west wall is solid and has no openings

## Footprint mismatch

Minor: footprint 8.9x6.1 m vs text 8.23x5.79 m (27x19 ft) — slight ML oversize; text dimensions sculpted centered in footprint frame (long axis WNW-ESE, east front = short end per text).

## Gaps

- Photos PDF is NPS not-digitized placeholder (22151 bytes, viewed p.1) — sculpted from Section 7 text only, no photo comparison
- Interior Pauly Jail cell block not modeled (interior)
- Door offset 'left of center' interpreted as north of center on east wall
- Eave 3.35 m from 10.5-ft ceiling; hip top 4.75 m estimated; Overture ML 2.68/4.01 m rejected as too low
- Sandstone/rolled-roofing colors inferred; text gives no color

## Judge / review summary

_No judge/review summary recorded in index.yaml._
