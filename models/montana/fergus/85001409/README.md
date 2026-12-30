---
nrhp_ref: '85001409'
nrhp_refs_all:
- '85001409'
name: Fergus County High School
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 412 6th Ave., S.
gers_id: 2199c384-9af2-4eea-8226-d04ffadd5f39
status: finished
publishable: true
held_reason: null
lon: -109.426525
lat: 47.060327
eave_height_m: 5.46
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001409
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85001409.py
model_file: models/montana/fergus/models-by-gers/2199c384-9af2-4eea-8226-d04ffadd5f39.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.426524
  lat: 47.0603096
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000c1c58a1a4c5b5bc09df4bef1b58747401c45d61a4a5b5bc02a1900aab8874740d3307c444c5b5bc03b1c5da5bb87474079b130444e5b5bc0adf71bedb8874740c1c58a1a4c5b5bc09df4bef1b5874740
  bbox:
  - -109.426652
  - 47.06024
  - -109.426398
  - 47.060414
  index_anchor_offset_m: 1.92
---

# 85001409 — Fergus County High School

412 6th Ave., S., Lewistown, Fergus County, Montana.

Status **finished**. GERS `2199c384-9af2-4eea-8226-d04ffadd5f39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001409.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large flat roof two-story rectangular mass
- center entrance section of three bays featuring two-story high pilasters with a large arched opening at the first floor of each bay
- bricked-in two-story high end bays
- slightly projected terra cotta cornice, a brick frieze with regularly spaced square terra cotta accents
- one-story cut stone lower level entrance
- Classroom windows are wood double hung 1/1 units ganged in a series of three or four each

## Gaps

- MATCH CONFLICT: manifest GERS 2199c384-9af2-4eea-8226-d04ffadd5f39 is a 13x14m house-class diamond ~100m from the school; model built on Overture cache complex 67446062-d961-41e6-bc69-90399d5e176b (OSM w192633856, 76m NW facade). Coordinator must confirm/replace GERS + manifest lon/lat before merge.
- NW facade window-group count (3 groups/side) inferred; photo p.1 crops both ends.
- Auditorium/gymnasium/heating-plant internal massing not differentiated; polygon extruded at uniform parapet height, notch edges fenestrated plainly.
- Entrance stone box size/position from photo proportion; incised lettering not modeled.
- Roof material color shared with foundation/entry stone (4-material writer limit).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
