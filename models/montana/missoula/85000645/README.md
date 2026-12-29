---
nrhp_ref: '85000645'
nrhp_refs_all:
- '85000645'
name: University Apartments
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 400-422 Roosevelt Ave.
gers_id: 21256d34-a351-4f30-9a6b-4e90a8576646
status: finished
publishable: true
held_reason: null
lon: -113.9978488
lat: 46.8622873
eave_height_m: 9.63
total_height_m: 9.63
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000645
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85000645.py
model_file: models/montana/missoula/models-by-gers/21256d34-a351-4f30-9a6b-4e90a8576646.gltf
index: models/montana/missoula/index.yaml
---

# 85000645 — University Apartments

400-422 Roosevelt Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `21256d34-a351-4f30-9a6b-4e90a8576646`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000645.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story apartment structure with a high parapet wall and a flat, built-up roof
- repetitive rhythm of six equal bays along Roosevelt Street
- facade is extended on the east side and angles north at a 45 degree angle
- wood cornice runs along the front of the building and along both ends
- bay windows in each of the apartments on the front have a large fixed glass window with a beveled, leaded glass transom above
- covered porches with a simplified square Roman Doric order columns

## Gaps

- Bay/porch rhythm regularized across six bays; easternmost triangular unit fenestration inferred from angled facade.
- Balustrades above porches missing per text — not modeled. Leaded transom simplified to mullioned band.
- North brick color difference not separable with single wall material.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
