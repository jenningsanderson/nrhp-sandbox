---
nrhp_ref: '94001068'
nrhp_refs_all:
- '94001068'
name: Ingomar Public School
state: montana
county: Rosebud
county_slug: rosebud
city: Ingomar
address: Second Ave.
gers_id: f0d646cb-9ecc-4372-9b73-6857ae054259
status: finished
publishable: true
held_reason: null
lon: -107.37287128571428
lat: 46.5768411
eave_height_m: 3.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001068
  review: pipeline/manual-review/94001068-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94001068.py
model_file: models/montana/rosebud/models-by-gers/f0d646cb-9ecc-4372-9b73-6857ae054259.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -107.37287128571428
  lat: 46.5768411
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1.json
  footprint_wkb_hex: 01030000000100000007000000ddefabcddad75ac07c45b75ed34947400d8b51d7dad75ac01a1131cad8494740fafce6b4ddd75ac0b5d5f6c0d8494740a6fe8bb1ddd75ac0037976f9d649474070552305e0d75ac0c8bce9f1d6494740c9586dfedfd75ac0468e194dd3494740ddefabcddad75ac07c45b75ed3494740
  bbox:
  - -107.3730481
  - 46.5767609
  - -107.3727297
  - 46.5769284
  index_anchor_offset_m: 0.71
---

# 94001068 — Ingomar Public School

Second Ave., Ingomar, Rosebud County, Montana.

Status **finished**. GERS `f0d646cb-9ecc-4372-9b73-6857ae054259`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch/tower positions inferred within L footprint from S photos
- Interior not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/94001068-REVIEW.md`._
