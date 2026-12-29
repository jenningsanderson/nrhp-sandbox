---
nrhp_ref: 03000923
nrhp_refs_all:
- 03000923
name: Snell, Walrond and Elizabeth, House
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 402 S. Lake St.
gers_id: c8dd9bcb-eedd-44d8-a5a1-7311a16fbec8
status: finished
publishable: true
held_reason: null
lon: -105.8379651
lat: 46.4043543
eave_height_m: 4.21
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000923
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture footprint (15.0x13.5m) includes west veranda and south bay-window
    bump and fits the house; split into main block / rear wing / SE addition / NE enclosed porches inside
    it is interpretation of S7+photos.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/03000923.py
model_file: models/montana/custer/models-by-gers/c8dd9bcb-eedd-44d8-a5a1-7311a16fbec8.gltf
index: models/montana/custer/index.yaml
---

# 03000923 — Snell, Walrond and Elizabeth, House

402 S. Lake St., Miles City, Custer County, Montana.

Status **finished**. GERS `c8dd9bcb-eedd-44d8-a5a1-7311a16fbec8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000923.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story home of bearing-wall brick construction has a historic two-story frame addition at the south east corner
- front half of the house is two full stories and covered with a side-gabled roof
- rear portion is one-and-one-half stories in height with a front gable roof
- green metal roof installed in 2001
- soft red local brick of the house was painted yellow in the 1930s
- facade (west elevation) features a one-story open porch with unfluted Doric columns

## Footprint mismatch

Minor: Overture footprint (15.0x13.5m) includes west veranda and south bay-window bump and fits the house; split into main block / rear wing / SE addition / NE enclosed porches inside it is interpretation of S7+photos.

## Gaps

- Main eave 6.1/ridge 8.4 by photo proportion; Overture ML height 4.21m rejected as too low for two full stories
- Enclosed NE porch internal split (screened vs mud room) simplified
- Shutter count/placement follows facade photos, remaining six per text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
