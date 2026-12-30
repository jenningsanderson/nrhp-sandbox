---
nrhp_ref: '89000201'
nrhp_refs_all:
- '89000201'
name: US Naval Air Station Dirigible Hangar B
state: oregon
county: Tillamook
county_slug: tillamook
city: Tillamook
address: Off US 101 2.5 mi. SE of Tillamook
gers_id: e2b21f4a-b431-4852-bbb6-90aafb873712
status: finished
publishable: true
held_reason: null
lon: -123.80444151666666
lat: 45.42077545
eave_height_m: 36.6
total_height_m: 53.44
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000201
  review: pipeline/manual-review/89000201-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable** (held preserved: false). independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000201.py
model_file: models/oregon/tillamook/models-by-gers/e2b21f4a-b431-4852-bbb6-90aafb873712.gltf
index: models/oregon/tillamook/index.yaml
anchor:
  lon: -123.80444151666666
  lat: 45.42077545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000002a34b51174f35ec0026ecca1fbb54640f6baa0199ff35ec063ba6b64b2b54640396ba63190f35ec019181ea0a0b546403830b95164f35ec0f33f5475eab5464069b235116cf35ec095325f14f3b546402a34b51174f35ec0026ecca1fbb54640
  bbox:
  - -123.8065857
  - 45.4189644
  - -123.802998
  - 45.4217417
  index_anchor_offset_m: 53.5
---

# 89000201 — US Naval Air Station Dirigible Hangar B

Off US 101 2.5 mi. SE of Tillamook, Tillamook, Tillamook County, Oregon.

Status **finished**. GERS `e2b21f4a-b431-4852-bbb6-90aafb873712`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000201.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Door height 120ft from substitute, not in nomination text read; arch profile estimated
- Contributing=2 but footprint Hangar B alone (A burned); ribs simplified from 51; modern rust weathering not modelled

## Judge / review summary

Review verdicts: Verdict: **publishable** (held preserved: false). independentReview: recorded (separate agent)
