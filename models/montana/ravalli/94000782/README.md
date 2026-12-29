---
nrhp_ref: '94000782'
nrhp_refs_all:
- '94000782'
name: DeNayer House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 327 Main
gers_id: 68851cde-3558-42b9-b88d-fdd70b4ab81f
status: finished
publishable: true
held_reason: null
lon: -114.094168
lat: 46.5088501
eave_height_m: 6.29
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000782
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Provisional/low-confidence match: Overture polygon ~20x12m rotated; house+porch
    ~11x13m fits east/south/north edges, irregular west tail likely rear addition/outbuilding merged —
    modelled as lower rear addition only, west tail not filled.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000782.py
model_file: models/montana/ravalli/models-by-gers/68851cde-3558-42b9-b88d-fdd70b4ab81f.gltf
index: models/montana/ravalli/index.yaml
---

# 94000782 — DeNayer House

327 Main, Stevensville, Ravalli County, Montana.

Status **finished**. GERS `68851cde-3558-42b9-b88d-fdd70b4ab81f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000782.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, frame, transitional Queen Anne/Colonial Revival style residence
- modified cross plan with the main axis running east to west
- medium-pitched, combination hipped and gabled roof, covered with wood shingles
- principal facade faces east toward Main Street
- gabled, windowless, wall dormer, covered with imbricated wood shingles
- bay window is located beneath the roof on the north half of the porch

## Footprint mismatch

Provisional/low-confidence match: Overture polygon ~20x12m rotated; house+porch ~11x13m fits east/south/north edges, irregular west tail likely rear addition/outbuilding merged — modelled as lower rear addition only, west tail not filled.

## Gaps

- Window units largely removed at nomination; 1/1 pattern restored from text
- Rear-west addition form inferred from p.9 only
- Imbricated dormer shingles represented by roof material, not individual shingles

## Judge / review summary

_No judge/review summary recorded in index.yaml._
