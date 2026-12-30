---
nrhp_ref: '87001273'
nrhp_refs_all:
- '87001273'
name: Simmonsen's House
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: 4 S. George St.
gers_id: 94741101-56e2-401f-b2b5-be04963ee77d
status: finished
publishable: true
held_reason: null
lon: -107.36862532
lat: 45.31368518000001
eave_height_m: 5.0
total_height_m: 5.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001273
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
  footprint_mismatch: Main block fits ML footprint 9.9 x 7.9 m (long axis E-W); projecting enclosed east
    entry is not in the straight east footprint edge and projects ~1.25 m east of it (evidence form from
    text+photo p.3).
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001273.py
model_file: models/montana/big_horn/models-by-gers/94741101-56e2-401f-b2b5-be04963ee77d.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.36862532
  lat: 45.31368518000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 01030000000100000005000000fa0967b796d75ac06ad322ec25a846402aa50cc196d75ac04567994528a84640701d88d198d75ac0a46fd23428a846404182e2c798d75ac0c9db5bdb25a84640fa0967b796d75ac06ad322ec25a84640
  bbox:
  - -107.3687023
  - 45.3136553
  - -107.368574
  - 45.313729
  index_anchor_offset_m: 1.27
---

# 87001273 — Simmonsen's House

4 S. George St., Lodge Grass, Big Horn County, Montana.

Status **finished**. GERS `94741101-56e2-401f-b2b5-be04963ee77d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001273.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- A long, narrow, rectangular single story frame dwelling
- It has a gable roof, with a brick chimney at the center of the roof ridge
- The front facade on the east, facing George St., has an enclosed entry, with a gable roof, with brackets under the eaves
- three adjacent windows next to the door on the north, covered by a cloth awning, and a window box supported by brackets under them
- Three brick steps with a metal railing led up to the entry
- wood shingles on the upper facade and horizontally laid planking over the lower exterior, with a single window south of the enclosed entry

## Footprint mismatch

Main block fits ML footprint 9.9 x 7.9 m (long axis E-W); projecting enclosed east entry is not in the straight east footprint edge and projects ~1.25 m east of it (evidence form from text+photo p.3).

## Gaps

- No text dimensions/heights; eave 3.1 m / ridge 5.35 m by photo proportion
- South and west elevations unseen in photos; fenestration inferred and labeled
- Metal step railing and awning cloth pattern simplified (stripes as geometry)
- Siding color from B/W photos - pale grey-green is an estimate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
