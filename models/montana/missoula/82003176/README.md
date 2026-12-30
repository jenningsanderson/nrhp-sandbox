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
lon: -113.99778010555555
lat: 46.874917044444445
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
anchor:
  lon: -113.99778010555555
  lat: 46.874917044444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000012000000ee96e480dd7f5cc03d80457efd6f474076018aecde7f5cc0d47fd6fcf86f4740ad79443bdd7f5cc016ffd2fdf76f474084bbb376db7f5cc0340411f3f66f4740c6b0790bda7f5cc09d048074fb6f47403150638cd97f5cc0df69d729fb6f474008759142d97f5cc0a9f4b814fc6f47401a564c00d97f5cc0020c70e6fc6f4740aeb6627fd97f5cc0c0a61831fd6f474014f538c2d87f5cc0067bb889ff6f4740431a1538d97f5cc0be8003ff0070474084317d0adb7f5cc0db3752110270474089bd0633dc7f5cc088afc0a101704740d69ccdf4dc7f5cc06022de3aff6f4740417e3672dd7f5cc089fdaf84ff6f47406b5908bcdd7f5cc0bf72ce99fe6f474059784dfedd7f5cc0665b17c8fd6f4740ee96e480dd7f5cc03d80457efd6f4740
  bbox:
  - -113.9979812
  - 46.8747238
  - -113.9976049
  - 46.8750631
  index_anchor_offset_m: 2.76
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
