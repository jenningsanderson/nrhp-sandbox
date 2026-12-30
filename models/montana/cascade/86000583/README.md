---
nrhp_ref: '86000583'
nrhp_refs_all:
- '86000583'
name: Randall, Harry E., House
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 1003 Fourth Ave. N
gers_id: 159088eb-9158-4e70-846d-1877ac721a21
status: finished
publishable: true
held_reason: null
lon: -111.28997477777779
lat: 47.50994566666667
eave_height_m: 5.38
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000583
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
  footprint_mismatch: 'Minor: OSM footprint 17.8x17.0m includes wraparound porch and north rear block;
    main walls inset 2.2m for porch, rear block to north edge. Footprint fits overall outline.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000583.py
model_file: models/montana/cascade/models-by-gers/159088eb-9158-4e70-846d-1877ac721a21.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.28997477777779
  lat: 47.50994566666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000404b57b08dd25bc0239eec6646c14740588d25ac8dd25bc07007ea9447c1474027a1f48590d25bc0e17a14ae47c147400f5f268a90d25bc00685419946c147408c6665fb90d25bc00685419946c147402d5e2c0c91d25bc0cceec9c342c14740f3c7b4368dd25bc05b7b9faa42c147403b8e1f2a8dd25bc0239eec6646c14740404b57b08dd25bc0239eec6646c14740
  bbox:
  - -111.290103
  - 47.509847
  - -111.289866
  - 47.51
  index_anchor_offset_m: 4.5
---

# 86000583 — Randall, Harry E., House

1003 Fourth Ave. N, Great Falls, Cascade County, Montana.

Status **finished**. GERS `159088eb-9158-4e70-846d-1877ac721a21`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000583.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- irregularly-shaped, two story wood frame building constructed on a sandstone foundation
- hexogonal bell-shaped turret capped by a decorative wrought iron lightning rod placed atop the southwest corner
- turret features five 1/1 double hung windows below patterned wood shingles and a denticulated cornice
- original rectangular bay window was enlarged into an elliptical shape
- gable fronted second story is covered with patterned wood shingles and features a recessed balcony with elliptical arch
- porch is supported by fluted Ionic columns and has dentils at the cornice

## Footprint mismatch

Minor: OSM footprint 17.8x17.0m includes wraparound porch and north rear block; main walls inset 2.2m for porch, rear block to north edge. Footprint fits overall outline.

## Gaps

- Eave 6.7m by two-story photo proportion; ML height 5.38m rejected as too low, manifest total 11.9m kept for turret finial
- Porch curve around turret approximated with straight S/E/W runs; spindle/lattice detail simplified to rails+balusters
- Wall colour light cream from B/W photos; exact historic paint colour not in nomination
- North rear oriel/attic arrangement from text+photo p.7, partly remodelled at nomination

## Judge / review summary

_No judge/review summary recorded in index.yaml._
