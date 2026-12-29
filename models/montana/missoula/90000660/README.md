---
nrhp_ref: '90000660'
nrhp_refs_all:
- '90000647'
- '90000660'
name: Garden City Drug
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 118 N. Higgins Ave.
gers_id: 513ab424-a9b3-4ae2-9c3a-6c38e8f3584c
status: finished
publishable: true
held_reason: null
lon: -113.9943509
lat: 46.8702124
eave_height_m: 13.78
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000660
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture GERS polygon is a 105x73m pentagon named ''Residence Inn Missoula
    Downtown'' - the modern hotel/whole block, not this 2-bay drugstore; ML height 13.78m is the hotel''s
    and was rejected. Evidence form only (9.0m wide x 22m deep x 9.0m, photo proportion, no dims in nomination)
    placed at north end of the footprint''s Higgins Ave west frontage with north side to the alley per
    text setting…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000660.py
model_file: models/montana/missoula/models-by-gers/513ab424-a9b3-4ae2-9c3a-6c38e8f3584c.gltf
index: models/montana/missoula/index.yaml
---

# 90000660 — Garden City Drug

118 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `513ab424-a9b3-4ae2-9c3a-6c38e8f3584c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000660.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story, stretcher bond brick commercial building with two front bays, four side bays
- second floor Romanesque arched windows, centered, recessed entryway
- roof is flat and has a large molded metal cornice with layered frieze board
- two bays set off by upper corbelling and separated by centered and corner pilasters
- upper part of the windows are fan-shaped with small, multi-pane leaded lights
- continuous rusticated belt course serves as a window sill and separates the first and second floors

## Footprint mismatch

MAJOR: Overture GERS polygon is a 105x73m pentagon named 'Residence Inn Missoula Downtown' - the modern hotel/whole block, not this 2-bay drugstore; ML height 13.78m is the hotel's and was rejected. Evidence form only (9.0m wide x 22m deep x 9.0m, photo proportion, no dims in nomination) placed at north end of the footprint's Higgins Ave west frontage with north side to the alley per text setting (east side of Higgins, north of Missoula Mercantile, alley north); rest of footprint left empty. Join needs coordinator review - building may be demolished/absorbed by hotel development.

## Gaps

- MAJOR footprint/join mismatch (see footprintMismatch): GERS polygon is the Residence Inn hotel block; model is evidence form anchored to Higgins frontage, not footprint-fitted.
- No dimensions in nomination; 9x22x9.0m estimated from photo proportions (2 front bays, 4 side bays, 2 tall stories).
- Storefront detail partly in deep shadow in photo p.1; cast-iron band/pillars/plate glass from text.
- South party wall and rear elevations undocumented; plain with few windows, inferred.
- Brick color not stated; warm brown-red from B/W photo tonality.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
