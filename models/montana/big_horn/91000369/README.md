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
lon: -107.6078835
lat: 45.7341365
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
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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
