---
nrhp_ref: '80002425'
nrhp_refs_all:
- '80002425'
name: U.S. Forest Service Remount Depot
state: montana
county: Missoula
county_slug: missoula
city: Huson
address: 2.4 mi. SW of Huson
gers_id: c4943112-6d19-4b68-818e-1fd9e6558505
status: finished
publishable: true
held_reason: null
lon: -114.39958322
lat: 47.06608138
eave_height_m: 4.3
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002425
  review: pipeline/manual-review/80002425-REVIEW.md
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
source_script: pipeline/manual/80002425.py
model_file: models/montana/missoula/models-by-gers/c4943112-6d19-4b68-818e-1fd9e6558505.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.39958322
  lat: 47.06608138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t3/phase1.json
  footprint_wkb_hex: 01030000000100000005000000ec1516dc8f995cc0130f289b72884740a811442795995cc0618d0ea37b884740fa939d2397995cc03f613f7a798847403e986fd891995cc0f0e2587270884740ec1516dc8f995cc0130f289b72884740
  bbox:
  - -114.3998498
  - 47.0659316
  - -114.3994055
  - 47.0662731
  index_anchor_offset_m: 94.31
---

# 80002425 — U.S. Forest Service Remount Depot

2.4 mi. SW of Huson, Huson, Missoula County, Montana.

Status **finished**. GERS `c4943112-6d19-4b68-818e-1fd9e6558505`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002425.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Complex: only barn modeled, other 12 contributing buildings not modeled
- Footprint length merged (39m vs 27.4m barn), gambrel approximated steep gable+break band
- Colours white/green from text, B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/80002425-REVIEW.md`._
