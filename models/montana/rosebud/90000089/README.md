---
nrhp_ref: '90000089'
nrhp_refs_all:
- '90000089'
name: First Presbyterian Church and Manse
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 1160--1180 Cedar St.
gers_id: 4eca5637-8133-46dd-9259-db183c9e2db5
status: finished
publishable: true
held_reason: null
lon: -106.67625625555556
lat: 46.26760477777778
eave_height_m: 8.55
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000089
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Overture polygon merges church+manse into one blob; sculpted as two separate masses
    inside its extent (manse west, church east), relative placement estimated.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000089.py
model_file: models/montana/rosebud/models-by-gers/4eca5637-8133-46dd-9259-db183c9e2db5.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.67625625555556
  lat: 46.26760477777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 010300000001000000090000002a08d45144ab5ac07573f1b73d224740b227261447ab5ac05a47551344224740ab64b61a48ab5ac031b43a3943224740db72897e48ab5ac07ec1131f44224740997dc3e949ab5ac0c617edf142224740ab306c8349ab5ac0d20d5e0542224740870f36864aab5ac09138752f41224740be2e68c647ab5ac0bea1f0d93a2247402a08d45144ab5ac07573f1b73d224740
  bbox:
  - -106.6764236
  - 46.267421
  - -106.6760449
  - 46.2677039
  index_anchor_offset_m: 5.09
---

# 90000089 — First Presbyterian Church and Manse

1160--1180 Cedar St., Forsyth, Rosebud County, Montana.

Status **finished**. GERS `4eca5637-8133-46dd-9259-db183c9e2db5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000089.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large, single-level traditional church structure displaying a form indicative of Prairie School design, although traditional Gothic detailing is present
- largely constructed of yellow brick, with a concrete foundation and asphalt-shingled gable roof
- tall, gabled clerestory of the nave is flanked by lower aisle areas displaying buttressed walls and multiple, small cross-gables (three on each side)
- primary entrance area (north) features a buttressed pavilion wall with a prominent, deeply-inset Gothic arch housing the double entry doors and a large, stained-glass window
- features prominent stone medallions and detail areas. A two-run series of concrete steps leads to the entry
- currently windowless south facade features a very large bricked-in Gothic arch window area

## Footprint mismatch

Overture polygon merges church+manse into one blob; sculpted as two separate masses inside its extent (manse west, church east), relative placement estimated.

## Gaps

- FOOTPRINT: Overture polygon merges church+manse into one 29x31m blob; separate masses placed inside its extent, gap/relative offset estimated from photos+text (manse west of church, both facing Cedar St).
- Church/manse share wall+roof materials in glTF writer: yellow brick texture also on manse clapboard (color correct, siding texture simplified); roof dark green-grey compromise asphalt/green shingles.
- West aisle + rear elevations inferred from east aisle photo + text (3 cross-gables each side, bricked south arch).
- Manse rear addition + east chimney from text; photo p.3 shows front/east only.
- Heights: ML 8.55m kept as clerestory eave; peaks inferred from photo proportions.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
