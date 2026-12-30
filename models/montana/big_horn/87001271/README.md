---
nrhp_ref: '87001271'
nrhp_refs_all:
- '87001271'
name: Cammock's Hotel
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: 28 N. Main St.
gers_id: c4ffcbeb-06e4-4b8f-a5c3-9f0bd40e115e
status: finished
publishable: true
held_reason: null
lon: -107.36380052
lat: 45.31495712
eave_height_m: 3.79
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001271
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor-moderate: 11.52x21.36m rectangle used as outer bounds incl. rear concrete-block
    addition; south porch-shed projects ~1.9m beyond south footprint wall (footprint excludes it).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001271.py
model_file: models/montana/big_horn/models-by-gers/c4ffcbeb-06e4-4b8f-a5c3-9f0bd40e115e.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.36380052
  lat: 45.31495712
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ced5a0794ad75ac089b48d3f51a8464010dfd3e649d75ac0979cc9ed4da84640248a7f8e45d75ac08a5ea16a4fa84640e2804c2146d75ac0e8b68ebb52a84640ced5a0794ad75ac089b48d3f51a84640
  bbox:
  - -107.3639206
  - 45.3148782
  - -107.3636204
  - 45.3150248
  index_anchor_offset_m: 2.43
---

# 87001271 — Cammock's Hotel

28 N. Main St., Lodge Grass, Big Horn County, Montana.

Status **finished**. GERS `c4ffcbeb-06e4-4b8f-a5c3-9f0bd40e115e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001271.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story rectangular commercial brick structure. Flat roof, with parapet stepped walls on the north and south sides
- East elevation facing Main St. has a central door, with a single concrete step
- Two large display windows, with four pane transoms, flank the door
- place for a central signboard, surrounded by bricks in a rowlock course
- second story of the east facade are three recessed 1/1 sash windows
- main brick work is of Flemish bond

## Footprint mismatch

Minor-moderate: 11.52x21.36m rectangle used as outer bounds incl. rear concrete-block addition; south porch-shed projects ~1.9m beyond south footprint wall (footprint excludes it).

## Gaps

- Signboard modeled blank (no lettering)
- Main/rear-addition depth split (17m + 4.36m) interpreted within footprint
- South porch-shed dimensions inferred from text only (not in photo)
- North ground windows inferred; upper count 4 vs 3 visible in photo
- Parapet height by photo proportion; Overture ML 3.79m rejected for 2 stories

## Judge / review summary

_No judge/review summary recorded in index.yaml._
