---
nrhp_ref: '97000976'
nrhp_refs_all:
- '97000976'
name: Sanders Gynmasium and Community Hall
state: montana
county: Treasure
county_slug: treasure
city: Sanders
address: Old Hwy 10, 6 mi. E of Hysham
gers_id: 50e1dbc5-a05e-4822-94be-7db210b16659
status: finished
publishable: true
held_reason: null
lon: -107.10214834000001
lat: 46.29065206
eave_height_m: 5.0
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000976.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000976.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000976
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Text quotes planned 50x70ft (15.2x21.3m); Overture polygon 11.3x20.8m - length agrees,
    width 3.9m narrower. Photo door scale supports narrower width, so model follows footprint and flags
    conflict rather than overriding on a planned-size newspaper quote.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000976.py
model_file: models/montana/treasure/models-by-gers/50e1dbc5-a05e-4822-94be-7db210b16659.gltf
index: models/montana/treasure/index.yaml
anchor:
  lon: -107.10214834000001
  lat: 46.29065206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000008ab03ca388c65ac064bd079e312547406d52769f88c65ac0fb69edc737254740b33d1f0a8bc65ac0baa871ca37254740d19be50d8bc65ac022fc8ba0312547408ab03ca388c65ac064bd079e31254740
  bbox:
  - -107.1022372
  - 46.2905767
  - -107.1020888
  - 46.2907651
  index_anchor_offset_m: 2.37
---

# 97000976 — Sanders Gynmasium and Community Hall

Old Hwy 10, 6 mi. E of Hysham, Sanders, Treasure County, Montana.

Status **finished**. GERS `50e1dbc5-a05e-4822-94be-7db210b16659`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000976.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- log, one-story building
- new gymnasium will be 50 feet by 70 feet in size
- eight-inch logs, sawed on three sides and left rustic on the outside
- eight rectangular windows, four placed high on each side
- transom window above the double door entry
- round window is centered in the front gable

## Footprint mismatch

Text quotes planned 50x70ft (15.2x21.3m); Overture polygon 11.3x20.8m - length agrees, width 3.9m narrower. Photo door scale supports narrower width, so model follows footprint and flags conflict rather than overriding on a planned-size newspaper quote.

## Gaps

- Text 50x70ft vs footprint 11.3x20.8m width conflict unresolved; model follows footprint+photo door scale
- Eave/ridge estimated from gable slope + 22ft interior clearance
- Contributing privy and coal shed not modeled (separate resources)
- Sign band plain, no lettering; east/west roof shingle difference not color-separated
- Manifest name typo 'Gynmasium' corrected to Gymnasium in model/result

## Judge / review summary

_No judge/review summary recorded in index.yaml._
