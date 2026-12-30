---
nrhp_ref: '94001021'
nrhp_refs_all:
- '94001021'
name: Ant Flat Ranger Station
state: montana
county: Lincoln
county_slug: lincoln
city: Fortine
address: Forest Service Rd. 36, 2 mi S of Fortine, Kootenai NF
gers_id: b5b558b2-3265-40ae-80fd-a2d329a1dc88
status: finished
publishable: true
held_reason: null
lon: -114.87740482
lat: 48.72372918
eave_height_m: 5.0
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001021
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94001021.py
model_file: models/montana/lincoln/models-by-gers/b5b558b2-3265-40ae-80fd-a2d329a1dc88.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -114.87740482
  lat: 48.72372918
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000004656c8a626b85cc07ce58b07a55c48403f90bc7328b85cc0a05f4a13a55c48400907318628b85cc0433ba759a05c484010cd3cb926b85cc01fc1e84da05c48404656c8a626b85cc07ce58b07a55c4840
  bbox:
  - -114.8774734
  - 48.7236421
  - -114.8773591
  - 48.7237877
  index_anchor_offset_m: 1.79
---

# 94001021 — Ant Flat Ranger Station

Forest Service Rd. 36, 2 mi S of Fortine, Kootenai NF, Fortine, Lincoln County, Montana.

Status **finished**. GERS `b5b558b2-3265-40ae-80fd-a2d329a1dc88`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001021.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- office is a two story, wood frame building
- gambrel roof covered with wood shakes
- warehouse built in 1934 as a garage and shop, one and one-half story, boards and battens, gable roof covered with metal
- Two, sliding, board and batten garage doors are located on the east elevation
- barn is a one and one-half story, log bearing building

## Gaps

- FOOTPRINT MISMATCH: 4-building complex, matched ML footprint (8.4x16.1m, N-S ridge, provisional) is warehouse #2300 only; office #2216, log barn #2400 and flammable storage #2517 (all E-W ridge/small) are not in this footprint and not modeled.
- Heights inferred from photo proportions, no Overture height.
- Wall hue inferred from B/W (weathered brown-grey); west/north window placement inferred from p.19.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
