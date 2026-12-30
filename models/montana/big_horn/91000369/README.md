---
nrhp_ref: '91000369'
nrhp_refs_all:
- '91000369'
name: First Baptist Church
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 524 N. Custer Ave.
gers_id: f5cabf53-a82d-4372-a2a8-9d1ebbdc057e
status: finished
publishable: true
held_reason: null
lon: -107.60786527272727
lat: 45.73414290909091
eave_height_m: 5.31
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000369
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000369.py
model_file: models/montana/big_horn/models-by-gers/f5cabf53-a82d-4372-a2a8-9d1ebbdc057e.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.60786527272727
  lat: 45.73414290909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b00000097917a4fe5e65ac0884a2366f6dd4640f699b33ee5e65ac00f7ee200fadd4640bf0af0dde6e65ac0b075a911fadd4640d74cbed9e6e65ac01af8510dfbdd4640897b2c7de8e65ac0eb73b515fbdd464071395e81e8e65ac06e861bf0f9dd4640ff91e9d0e9e65ac03f027ff8f9dd46408847e2e5e9e65ac05fb7088cf5dd464007d15ad1e6e65ac0ee43de72f5dd46401f1329cde6e65ac058c6866ef6dd464097917a4fe5e65ac0884a2366f6dd4640
  bbox:
  - -107.608026
  - 45.734053
  - -107.607742
  - 45.734225
  index_anchor_offset_m: 1.58
---

# 91000369 — First Baptist Church

524 N. Custer Ave., Hardin, Big Horn County, Montana.

Status **finished**. GERS `f5cabf53-a82d-4372-a2a8-9d1ebbdc057e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000369.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, cruciform-shaped, log building built in the Craftsman style
- cross-gabled roof covered with wood shingles
- Logs have saddle notches and the sawn butt ends grow shorter to the tops of the walls lending a battered effect to each corner
- Gable ends are sheathed with vertical log slabs
- concrete handicap access ramp to its main entry, which is centrally-located at the east end
- entry consists of a pair of simple, flush wooden doors with an eight-light transom

## Gaps

- FOOTPRINT MISMATCH: OSM footprint south wall flush y=-8.9 west of south transept (SW quadrant filled); text/photo cruciform implies stepped nave south wall. Sculpted cruciform within footprint bbox, SW excess omitted, flagged for coordinator/OSM review.
- South and west elevations not photographed; fenestration mirrored from north/east photos and text (south transept windows flank cobble chimney-mast), labeled inference.
- ML height 5.31 m rejected as ridge measure; heights inferred from photo proportions. Log color dark brown from B/W photos (stained logs), exact stain unknown.
- Battered corner log-ends simplified to light corner stacks; saddle notches and 9-over-1 muntin pattern simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
