---
nrhp_ref: '91000371'
nrhp_refs_all:
- '91000371'
name: Boyum, John, House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 225 W. Sixth St.
gers_id: 99c568ec-4dae-4231-bddb-1938cbab10ca
status: finished
publishable: true
held_reason: null
lon: -107.61020937142858
lat: 45.73454661428571
eave_height_m: 3.3
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000371
  review: pipeline/manual-review/91000371-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 4
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000371.py
model_file: models/montana/big_horn/models-by-gers/99c568ec-4dae-4231-bddb-1938cbab10ca.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.61020937142858
  lat: 45.73454661428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 01030000000100000007000000104e55eb0ee75ac0af0221fe06de464099034e000fe75ac075c8cd7003de4640c4d0eae40ce75ac099147a5803de464017b83cd60ce75ac08613e2db05de4640ca79b5920ce75ac0331587d805de4640eedc6a8c0ce75ac0141049e306de4640104e55eb0ee75ac0af0221fe06de4640
  bbox:
  - -107.6102906
  - 45.7344771
  - -107.6101409
  - 45.7345884
  index_anchor_offset_m: 15.18
---

# 91000371 — Boyum, John, House

225 W. Sixth St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `99c568ec-4dae-4231-bddb-1938cbab10ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000371.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage E rear contributing separate footprint not modeled
- Shingle/clapboard bands simplified, colours from B/W photo + text only
- NE footprint notch is ML geometry, roof prism covers it

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/91000371-REVIEW.md`._
