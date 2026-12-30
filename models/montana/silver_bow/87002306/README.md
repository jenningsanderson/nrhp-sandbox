---
nrhp_ref: '87002306'
nrhp_refs_all:
- '87002306'
name: Madison Grade School
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 45 E. Greenwood
gers_id: a7234907-c2eb-48f1-b079-4cae883250be
status: finished
publishable: true
held_reason: null
lon: -112.53630740000001
lat: 45.9897682
eave_height_m: 4.6
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002306
  review: pipeline/manual-review/87002306-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002306.py
model_file: models/montana/silver_bow/models-by-gers/a7234907-c2eb-48f1-b079-4cae883250be.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.53630740000001
  lat: 45.9897682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 010300000001000000050000006fbc3b3256225cc0b3b112f3acfe4640cc2555db4d225cc0b3b112f3acfe4640cc2555db4d225cc01afcfd62b6fe46406fbc3b3256225cc01afcfd62b6fe46406fbc3b3256225cc0b3b112f3acfe4640
  bbox:
  - -112.536511
  - 45.989653
  - -112.536002
  - 45.989941
  index_anchor_offset_m: 38.51
---

# 87002306 — Madison Grade School

45 E. Greenwood, Butte, Silver Bow County, Montana.

Status **finished**. GERS `a7234907-c2eb-48f1-b079-4cae883250be`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002306.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rectangle merges 1917 school + 1955 rear extension; gable projections not traced
- Rear extension modelled as flat-roof north strip
- Terra-cotta detail simplified to bands/towers

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/87002306-REVIEW.md`._
