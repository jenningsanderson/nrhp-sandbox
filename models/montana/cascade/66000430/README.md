---
nrhp_ref: '66000430'
nrhp_refs_all:
- '66000430'
name: Russell, Charles M., House and Studio
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 1217-1219 4th Ave., N.
gers_id: 090d6dba-4f32-4d0f-8f12-27b2703ef56b
status: finished
publishable: true
held_reason: null
lon: -111.28555659999999
lat: 47.50999718
eave_height_m: 5.35
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000430.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000430.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000430
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint is a plain 11.7x17.3 m OSM rectangle (house bounding box incl. east porch
    + west bay); L-shape sculpted inside it, rectangle corners empty. The log-cabin studio (separate contributing
    building west of house, with stone chimney and log gallery addition) is not in this footprint and
    is not modeled.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/66000430.py
model_file: models/montana/cascade/models-by-gers/090d6dba-4f32-4d0f-8f12-27b2703ef56b.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.28555659999999
  lat: 47.50999718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a70c778945d25bc0fe45d09849c147406a8c310b48d25bc0b77f65a549c1474023c6c61748d25bc0b907d79244c147405f460c9645d25bc001ce418644c14740a70c778945d25bc0fe45d09849c14740
  bbox:
  - -111.2856502
  - 47.5099037
  - -111.2854942
  - 47.51006
  index_anchor_offset_m: 2.06
---

# 66000430 — Russell, Charles M., House and Studio

1217-1219 4th Ave., N., Great Falls, Cascade County, Montana.

Status **finished**. GERS `090d6dba-4f32-4d0f-8f12-27b2703ef56b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/66000430.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- frame one and a half story structure, clapboarded and painted white
- entrance on the southeast, sheltered by a roofed wooden porch
- stretches halfway across the front and wraps around the corner and part way down the east side
- one-story bay in the middle of the west side
- main north-south gable roof is intersected by a cross gable
- large square single pane window on the west living room wall

## Footprint mismatch

Footprint is a plain 11.7x17.3 m OSM rectangle (house bounding box incl. east porch + west bay); L-shape sculpted inside it, rectangle corners empty. The log-cabin studio (separate contributing building west of house, with stone chimney and log gallery addition) is not in this footprint and is not modeled.

## Gaps

- Log studio contributing building not modeled (separate footprint needed)
- Cross gables east/west simplified: protruding dormer geometry read as fins in renders 1-3 and was removed; upper west window retained, east cross-gable window omitted
- Interior-derived window placement on east/north inferred; stained glass modeled as dark glazing, no colour pattern
- House moved 1973; model at present footprint orientation, front south to 4th Ave N

## Judge / review summary

_No judge/review summary recorded in index.yaml._
