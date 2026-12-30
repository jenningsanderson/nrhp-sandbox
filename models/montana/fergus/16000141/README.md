---
nrhp_ref: '16000141'
nrhp_refs_all:
- '16000141'
name: Stafford's Grocery
state: montana
county: Fergus
county_slug: fergus
city: Winifred
address: 201 Main St.
gers_id: cd829d05-ffde-4b35-9dc2-9215b26ba7b5
status: finished
publishable: true
held_reason: null
lon: -109.37643659999999
lat: 47.5591058
eave_height_m: 3.68
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000141
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'ML footprint 9.09x35.59m: length fits 80ft historic + rear addition, but width
    9.09m exceeds documented 25ft (7.62m) historic width by ~1.5m; model uses footprint width, flagged.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/16000141.py
model_file: models/montana/fergus/models-by-gers/cd829d05-ffde-4b35-9dc2-9215b26ba7b5.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.37643659999999
  lat: 47.5591058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000d09b8a5418585bc0ac1bef8e8cc74740b3d0ce6916585bc0ac1bef8e8cc7474012d9075916585bc0bfd7101c97c747402fa4c34318585bc0bfd7101c97c74740d09b8a5418585bc0ac1bef8e8cc74740
  bbox:
  - -109.376485
  - 47.558977
  - -109.376364
  - 47.559299
  index_anchor_offset_m: 3.67
---

# 16000141 — Stafford's Grocery

201 Main St., Winifred, Fergus County, Montana.

Status **finished**. GERS `cd829d05-ffde-4b35-9dc2-9215b26ba7b5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000141.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story sandstone Western Commercial style building
- historic section of the building measures 25 feet wide and 80 feet in length
- shed roof with stepped parapet walls
- centrally located recessed arcaded entry
- five fixed purple prism glass windows
- lower zone of the façade is clad with vertical board-and-batten siding

## Footprint mismatch

ML footprint 9.09x35.59m: length fits 80ft historic + rear addition, but width 9.09m exceeds documented 25ft (7.62m) historic width by ~1.5m; model uses footprint width, flagged.

## Gaps

- Separate Photos PDF fetch returned a 1965-byte PNG placeholder; nomination photos viewed embedded in Text PDF pp.31,34,35,40.
- Sign lettering represented by raised ticks only; no text geometry/texture.
- Parapet height 4.7m from photo proportion; Overture ML height 3.68m rejected as too low for door+transom+sign stack.
- Rear addition depth split (11.2m) inferred from footprint length minus 80ft historic section.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
