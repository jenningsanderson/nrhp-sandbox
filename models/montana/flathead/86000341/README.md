---
nrhp_ref: '86000341'
nrhp_refs_all:
- '86000341'
name: Fielding Snowshoe Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Off US 2
gers_id: 58493e7a-24c8-44d9-a18d-0b713b9119ff
status: finished
publishable: true
held_reason: null
lon: -113.45703504000001
lat: 48.28647104
eave_height_m: 3.0
total_height_m: 4.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000341
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint 5.38x6.10m is wider E/W and shorter N/S than nomination
    text 16ft x 25ft (4.88x7.62m) and does not clearly include the south gabled enclosure; sculpted to
    text dimensions centred on footprint with enclosure projecting south beyond polygon — evidence form
    over polygon.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000341.py
model_file: models/montana/flathead/models-by-gers/58493e7a-24c8-44d9-a18d-0b713b9119ff.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.45703504000001
  lat: 48.28647104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000da0418963f5d5cc0cdb79965aa24484068bfffa03f5d5cc09656e828ac244840e5ac99c6405d5cc0de1c531cac24484056f2b1bb405d5cc0a93ddb59aa244840da0418963f5d5cc0cdb79965aa244840
  bbox:
  - -113.4570786
  - 48.2864487
  - -113.457006
  - 48.2865039
  index_anchor_offset_m: 0.79
---

# 86000341 — Fielding Snowshoe Patrol Cabin

Off US 2, West Glacier, Flathead County, Montana.

Status **finished**. GERS `58493e7a-24c8-44d9-a18d-0b713b9119ff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000341.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular (25 N/S x 16 E/W), frame, gable-roofed cabin with wood shingles
- partially visible rock alignment foundation
- metal stove pipe in the roof
- wide lapboard walls with corner boards
- Solid wood, barricaded windows are centered on the east, north, and west walls
- gabled enclosure to the south has east and west walls, opens to the south

## Footprint mismatch

MAJOR: Overture footprint 5.38x6.10m is wider E/W and shorter N/S than nomination text 16ft x 25ft (4.88x7.62m) and does not clearly include the south gabled enclosure; sculpted to text dimensions centred on footprint with enclosure projecting south beyond polygon — evidence form over polygon.

## Gaps

- Photos PDF pp.3-6 are interior/pit toilet, no other exterior view; west/north elevations from text only
- Enclosure depth/side-wall height estimated from photo p.1
- Interior addendum features not modeled
- Stove pipe rises above ridge
- Lapboard color weathered brown estimated from B/W photo

## Judge / review summary

_No judge/review summary recorded in index.yaml._
