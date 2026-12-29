---
nrhp_ref: '82003176'
nrhp_refs_all:
- '82003176'
name: St. Francis Xavier Church
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 420 W. Pine St.
gers_id: 46100107-784d-4f9c-9c44-b05b20a202ea
status: finished
publishable: true
held_reason: null
lon: -113.9977707
lat: 46.8748929
eave_height_m: 12.08
total_height_m: 43.89
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003176
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: cruciform footprint fits nave/transept/apse well (35.3x17.5m nave vs text
    54x122ft=16.5x37.2m); central tower projects 1.25m beyond the flat SW footprint end as interpretation
    of Photo p.1, and transept projection position is mid-nave vs text fifth bay.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003176.py
model_file: models/montana/missoula/models-by-gers/46100107-784d-4f9c-9c44-b05b20a202ea.gltf
index: models/montana/missoula/index.yaml
---

# 82003176 — St. Francis Xavier Church

420 W. Pine St., Missoula, Missoula County, Montana.

Status **finished**. GERS `46100107-784d-4f9c-9c44-b05b20a202ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003176.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- monumental Romanesque Revival structure with a central square tower at the entrance
- polygonal tent roof spire
- cruciform plan and measuring 54 x 122 feet
- brick walls laid in a 7-course English bond, supported by a 7 foot high random stone base
- height of the tower from the ground to the top of the cross on the belfry is 144 feet
- side walls divided into six vertical bays with the transepts occurring in the fifth bay

## Footprint mismatch

Minor: cruciform footprint fits nave/transept/apse well (35.3x17.5m nave vs text 54x122ft=16.5x37.2m); central tower projects 1.25m beyond the flat SW footprint end as interpretation of Photo p.1, and transept projection position is mid-nave vs text fifth bay.

## Gaps

- Interior (Photo p.3) not modeled.
- Transept projections in footprint sit mid-nave (u -0.8..5.65) rather than text fifth-of-six bays near apse; footprint kept and flagged.
- Tower stage heights between gable peak and belfry are photo-proportioned; only eave (33.5ft) and total (144ft) are NRHP-stated.
- Clock face modeled as plain disc, no hands/numerals.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
