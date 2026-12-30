---
nrhp_ref: '91000374'
nrhp_refs_all:
- '91000374'
name: Eder, Charles S., House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 416 W. Third St.
gers_id: 0fdda678-7466-4b1a-85fa-10ea1d2ed626
status: finished
publishable: true
held_reason: null
lon: -107.61290841818182
lat: 45.73112790909091
eave_height_m: 3.55
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000374
  review: pipeline/manual-review/91000374-REVIEW.md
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
source_script: pipeline/manual/91000374.py
model_file: models/montana/big_horn/models-by-gers/0fdda678-7466-4b1a-85fa-10ea1d2ed626.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.61290841818182
  lat: 45.73112790909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000004da48f543ae75ac01aa54bff92dd46402ba6d24f38e75ac020d84c1993dd4640a83ae46638e75ac0000f56ad96dd4640c5950e3139e75ac0061445a396dd464000529b3839e75ac0598231c797dd46402a58e36c3ae75ac0e20918b897dd4640ee9b56653ae75ac08f9b2b9496dd4640beb8f9eb3ae75ac0e99e758d96dd4640ee3c96e33ae75ac06c83c94395dd4640fabc3d633ae75ac013807f4a95dd46404da48f543ae75ac01aa54bff92dd4640
  bbox:
  - -107.6129713
  - 45.7310485
  - -107.612812
  - 45.7311944
  index_anchor_offset_m: 41.52
---

# 91000374 — Eder, Charles S., House

416 W. Third St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `0fdda678-7466-4b1a-85fa-10ea1d2ed626`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000374.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- ML footprint N front narrower than photo triple-window facade; front windows compressed
- Intersecting roof simplified to two prisms
- Colours inferred from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/91000374-REVIEW.md`._
