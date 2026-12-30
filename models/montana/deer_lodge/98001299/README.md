---
nrhp_ref: '98001299'
nrhp_refs_all:
- '98001299'
name: Alpine Apartments
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 200 Hickory
gers_id: 59346680-9b91-4419-9399-f2d9ecd59ae2
status: finished
publishable: true
held_reason: null
lon: -112.95496855555557
lat: 46.12925422222222
eave_height_m: 5.69
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001299
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR footprint flag: ML polygon is a skewed blob; east (30.6m) and north (21.7m)
    edges define the rotated rectangle and I-plan is regularized inside them. SW blob (to U=-24.4,V=-20.8)
    merges rear additions, modeled simplified beyond rear wall. Front wings/recess depth (3.4m) from text+photo,
    not footprint.'
  gaps_count: null
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001299.py
model_file: models/montana/deer_lodge/models-by-gers/59346680-9b91-4419-9399-f2d9ecd59ae2.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95496855555557
  lat: 46.12925422222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000f0879fff1e3d5cc0022cf2eb871047400ea14acd1e3d5cc0e3defc868910474075029a081b3d5cc0eacf7ea48810474082caf8f7193d5cc01bd9959691104740a304fd851e3d5cc0265305a3921047402ca0504f1f3d5cc0bea085048c10474002d9ebdd1f3d5cc0009013268c1047404f5c8e57203d5cc05586713788104740f0879fff1e3d5cc0022cf2eb87104740
  bbox:
  - -112.955099
  - 46.129148
  - -112.95471
  - 46.129475
  index_anchor_offset_m: 13.84
---

# 98001299 — Alpine Apartments

200 Hickory, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `59346680-9b91-4419-9399-f2d9ecd59ae2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001299.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- building is three stories and rests on a raised basement
- plan is I-shaped: a rectangle flanked by wings
- walls of red brick
- Asphalt covers the flat roof
- pair of one-light casement windows with square, fixed one-light transoms
- stepped parapet wall appears on the flanking wings

## Footprint mismatch

MAJOR footprint flag: ML polygon is a skewed blob; east (30.6m) and north (21.7m) edges define the rotated rectangle and I-plan is regularized inside them. SW blob (to U=-24.4,V=-20.8) merges rear additions, modeled simplified beyond rear wall. Front wings/recess depth (3.4m) from text+photo, not footprint.

## Gaps

- S
- e
- e
-  
- R
- E
- V
- I
- E
- W
- .
- m
- d
-  
- g
- a
- p
- s
-  
- s
- e
- c
- t
- i
- o
- n

## Judge / review summary

_No judge/review summary recorded in index.yaml._
