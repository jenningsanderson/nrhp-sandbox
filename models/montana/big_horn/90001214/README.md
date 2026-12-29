---
nrhp_ref: '90001214'
nrhp_refs_all:
- '90001214'
name: St. Xavier Mission Church and Rectory
state: montana
county: Big Horn
county_slug: big_horn
city: St. Xavier
address: On Big Horn River in the Crow Indian Reservation
gers_id: e9a533dd-86d1-4440-8fcc-5e496112ea85
status: finished
publishable: true
held_reason: null
lon: -107.727775
lat: 45.4632962
eave_height_m: 5.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001214
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint is church only (24.3x13.43m, east gable front) and fits the modeled church;
    contributing rectory 38ft south is outside the footprint and not modeled. Height override: manifest
    total8.2m area-default rejected vs photo pitch.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90001214.py
model_file: models/montana/big_horn/models-by-gers/e9a533dd-86d1-4440-8fcc-5e496112ea85.gltf
index: models/montana/big_horn/index.yaml
---

# 90001214 — St. Xavier Mission Church and Rectory

On Big Horn River in the Crow Indian Reservation, St. Xavier, Big Horn County, Montana.

Status **finished**. GERS `e9a533dd-86d1-4440-8fcc-5e496112ea85`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001214.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, wood frame, rectangular building with a gable roof covered with asphalt shingles
- sheathed with the original beveled lapped siding
- sets on a rubble stone foundation
- On each side of the main entry there is a pointed-arch window
- small rose window graces the gable end
- Along each side of the church are five pointed arch-windows

## Footprint mismatch

Footprint is church only (24.3x13.43m, east gable front) and fits the modeled church; contributing rectory 38ft south is outside the footprint and not modeled. Height override: manifest total8.2m area-default rejected vs photo pitch.

## Gaps

- Rectory (contributing, 38ft south, photos pp.5,7) not in footprint and not modeled.
- Heights by photo pitch over footprint width; manifest area-default eave5.0/total8.2 rejected as inconsistent with steep gable in photos.
- South side windows mirrored from north photo p.3 + text five-per-side; west rear small window is labeled inference (text: rear plain siding).
- Chimney position/height from photo p.1 only.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
