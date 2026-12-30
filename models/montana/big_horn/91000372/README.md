---
nrhp_ref: '91000372'
nrhp_refs_all:
- '91000372'
name: Sullivan Rooming House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 217 W. Sixth St.
gers_id: f4c610a6-cb3e-4819-8491-2ec6257b1754
status: finished
publishable: true
held_reason: null
lon: -107.60992664
lat: 45.7345502
eave_height_m: 3.45
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000372
  review: pipeline/manual-review/91000372-REVIEW.md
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
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000372.py
model_file: models/montana/big_horn/models-by-gers/f4c610a6-cb3e-4819-8491-2ec6257b1754.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.60992664
  lat: 45.7345502
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000e4fb3d0c08e75ac038143e5b07de46406cd674980ae75ac0f01fc14307de4640a15f00860ae75ac0f217c45103de46401a85c9f907e75ac0a54c6a6803de4640e4fb3d0c08e75ac038143e5b07de4640
  bbox:
  - -107.6100217
  - 45.7344763
  - -107.6098618
  - 45.7345995
  index_anchor_offset_m: 16.44
---

# 91000372 — Sullivan Rooming House

217 W. Sixth St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `f4c610a6-cb3e-4819-8491-2ec6257b1754`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000372.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Stucco garage E rear contributing separate footprint not modeled
- Screen porch mullion rhythm simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/91000372-REVIEW.md`._
