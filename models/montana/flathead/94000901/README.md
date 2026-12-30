---
nrhp_ref: '94000901'
nrhp_refs_all:
- '94000901'
name: Long House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 393 8th Ave. E. N.
gers_id: 59d6139f-91d2-45df-a1af-95cc2456fedc
status: finished
publishable: true
held_reason: null
lon: -114.30367740000001
lat: 48.2058834
eave_height_m: 5.66
total_height_m: 8.12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000901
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
  footprint_mismatch: 'Minor: footprint 17.7x10.5m fits house; porch recess/bay projection extend slightly
    beyond polygon edges as in photos.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000901.py
model_file: models/montana/flathead/models-by-gers/59d6139f-91d2-45df-a1af-95cc2456fedc.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.30367740000001
  lat: 48.2058834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000020f12bd670935cc0a3af20cd581a4840fe9c82fc6c935cc09dbe9eaf591a4840c26a2c616d935cc01e3526c45c1a4840fc00a43671935cc02426a8e15b1a484020f12bd670935cc0a3af20cd581a4840
  bbox:
  - -114.303785
  - 48.205835
  - -114.303527
  - 48.205956
  index_anchor_offset_m: 2.06
---

# 94000901 — Long House

393 8th Ave. E. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `59d6139f-91d2-45df-a1af-95cc2456fedc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000901.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- wide, bracket-supported eaves, exposed rafter tails
- bay window on the south
- recessed full-width front porch, battered porch supports
- front gabled dormer
- returned eaves
- wood shingles above the first floor

## Footprint mismatch

Minor: footprint 17.7x10.5m fits house; porch recess/bay projection extend slightly beyond polygon edges as in photos.

## Gaps

- Garage outbuilding (Photos p.7) separate, not modeled
- North/rear fenestration inferred from oblique photos
- Shingle vs clapboard shown as single wall material with break strip; colors from B/W photos inferred light siding/dark metal roof
- Front 'gabled dormer' modeled as east gable end per Photos p.3; text wording ambiguous

## Judge / review summary

_No judge/review summary recorded in index.yaml._
