---
nrhp_ref: 06001179
nrhp_refs_all:
- 06001179
name: Troy Jail
state: montana
county: Lincoln
county_slug: lincoln
city: Troy
address: 316 E. Yaak Ave.
gers_id: 33ae7394-73a8-4ac0-9236-d039abc0b784
status: finished
publishable: true
held_reason: null
lon: -115.8901545
lat: 48.46298718
eave_height_m: 5.05
total_height_m: 4.43
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001179
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: matched Overture polygon is the Troy Fire Department building (21x42m, named
    ''Troy Fire Department'' in Overture, ML height 5.05m), not the 6.1x12.2m jail. Evidence-form jail
    centered on polygon centroid, facade ESE along street grid implied by polygon axes; polygon not filled.
    Join needs coordinator review.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06001179.py
model_file: models/montana/lincoln/models-by-gers/33ae7394-73a8-4ac0-9236-d039abc0b784.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -115.8901545
  lat: 48.46298718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000063c790adf8f85cc046c1429c3d3b4840bf38a748f4f85cc0805df2e43f3b4840e1021ab6f7f85cc09e93837e4b3b48408591031bfcf85cc063f7d335493b484063c790adf8f85cc046c1429c3d3b4840
  bbox:
  - -115.8903873
  - 48.4628177
  - -115.8899099
  - 48.4632414
  index_anchor_offset_m: 4.71
---

# 06001179 — Troy Jail

316 E. Yaak Ave., Troy, Lincoln County, Montana.

Status **finished**. GERS `33ae7394-73a8-4ac0-9236-d039abc0b784`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001179.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 20' by 40', solidly-constructed compact building of poured concrete
- roof slopes gently to the rear of the building
- door and windows have concrete pediment shaped lintels
- words TROY JAIL have been stamped into an recessed rectangular panel
- beneath a bracketed concrete cornice
- north (side) elevation features a three-stepped parapet wall

## Footprint mismatch

MAJOR: matched Overture polygon is the Troy Fire Department building (21x42m, named 'Troy Fire Department' in Overture, ML height 5.05m), not the 6.1x12.2m jail. Evidence-form jail centered on polygon centroid, facade ESE along street grid implied by polygon axes; polygon not filled. Join needs coordinator review.

## Gaps

- Height 4.35m by photo proportion; text gives plan dimensions only
- South windows boarded in photos; modeled as barred glazing per text
- Exact position on lot unknown; centered on matched polygon centroid
- Name panel modeled blank, no lettering

## Judge / review summary

_No judge/review summary recorded in index.yaml._
