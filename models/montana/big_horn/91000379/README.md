---
nrhp_ref: '91000379'
nrhp_refs_all:
- '91000379'
name: St. Joseph Catholic Church
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 710 N. Custer Ave.
gers_id: bb2b8eb7-f664-4d01-bf8b-329f3270d59c
status: finished
publishable: true
held_reason: null
lon: -107.6079076125
lat: 45.73580465
eave_height_m: 5.0
total_height_m: 16.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000379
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
  footprint_mismatch: 'Footprint is a plain 24.4x12.8m rectangle; interpreted as including projecting
    tower/porch at west and rear vestibule at east (nave front x=-10.8, rear x=10.6), porch steps extend
    ~1.3m west of polygon. Manifest total height 13.84m is area-default and rejected: eave 6.6/ridge 10.6/spire
    cross 16.9m by photo proportion. Photo p.1 rear addition looks larger/flat-roofed than text''s small
    gabled vest…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000379.py
model_file: models/montana/big_horn/models-by-gers/bb2b8eb7-f664-4d01-bf8b-329f3270d59c.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.6079076125
  lat: 45.73580465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000008000000c629841fe6e65ac0f39194f430de464082f79f46ebe65ac07c197be530de464070bac040ebe65ac007f5882c2dde4640356090f4e9e65ac05af3e32f2dde46405aa1a3b0e6e65ac03074362e2dde4640c629841fe6e65ac03074362e2dde4640c629841fe6e65ac077ecb13e2fde4640c629841fe6e65ac0f39194f430de4640
  bbox:
  - -107.6081101
  - 45.7357536
  - -107.6077956
  - 45.735869
  index_anchor_offset_m: 4.07
---

# 91000379 — St. Joseph Catholic Church

710 N. Custer Ave., Hardin, Big Horn County, Montana.

Status **finished**. GERS `bb2b8eb7-f664-4d01-bf8b-329f3270d59c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000379.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- traditional, rectangular, gable-roofed building with a vestibule and steepled tower centrally located on the front end
- Brick bearing walls set on an elevated concrete foundation tooled to simulate cut stone
- pair of unadorned modern wooden doors surmounted by a Gothic transom with simple Gothic tracery
- Two small Gothic windows sit above the overdoor, just below an architrave moulding which wraps around the square steeple tower
- architrave moulding, at the level of the peak of the main gable roof, forms the square base for the octagonal steeple roof
- large louvered Gothic opening with tracery

## Footprint mismatch

Footprint is a plain 24.4x12.8m rectangle; interpreted as including projecting tower/porch at west and rear vestibule at east (nave front x=-10.8, rear x=10.6), porch steps extend ~1.3m west of polygon. Manifest total height 13.84m is area-default and rejected: eave 6.6/ridge 10.6/spire cross 16.9m by photo proportion. Photo p.1 rear addition looks larger/flat-roofed than text's small gabled vestibule; text form modeled.

## Gaps

- Heights are photo-proportion estimates; no dimensioned height in nomination.
- Rear vestibule form follows text; photo p.1 suggests a larger later rear addition.
- Tracery simplified to center mullion; louver slats not modeled.
- Guardrails modeled as plain rails.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
