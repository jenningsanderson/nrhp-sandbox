---
nrhp_ref: '79003779'
nrhp_refs_all:
- '79003779'
name: Yegen, Christian, House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 208 S. 35th St.
gers_id: 6d95e207-707a-4b59-8b3d-2f874a02b0ed
status: finished
publishable: true
held_reason: null
lon: -108.5110203
lat: 45.7739234
eave_height_m: 5.59
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003779
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture 24.2x11.2m rectangle used as porch+main (15.2m deep)+1950s rear
    addition along depth, short NE edge as 35-ft front per photo captions (NE/East elevations); main/addition
    split is interpretation.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79003779.py
model_file: models/montana/yellowstone/models-by-gers/6d95e207-707a-4b59-8b3d-2f874a02b0ed.gltf
index: models/montana/yellowstone/index.yaml
---

# 79003779 — Yegen, Christian, House

208 S. 35th St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `6d95e207-707a-4b59-8b3d-2f874a02b0ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003779.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and a half story red brick Queen Anne styled building
- Approximately 35 feet wide by 50 feet deep
- soft red brick with sandstone key stones and sandstone lintals and sills
- roof was originally wood shingle with a variety of gables projecting from it
- porch roof is supported by cast stone pairs of Ionic columns
- porch was enclosed with fixed beveled glass panels

## Footprint mismatch

Minor: Overture 24.2x11.2m rectangle used as porch+main (15.2m deep)+1950s rear addition along depth, short NE edge as 35-ft front per photo captions (NE/East elevations); main/addition split is interpretation.

## Gaps

- Eave/ridge heights estimated from photo proportion; Overture ML 5.59/8.56m rejected as too low for raised basement+2.5 stories (flagged).
- Exact cross-gable/dormer arrangement simplified from photos; NW/rear elevations inferred.
- Porch enclosure glass modelled dark; beveled-glass detail not modelled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
