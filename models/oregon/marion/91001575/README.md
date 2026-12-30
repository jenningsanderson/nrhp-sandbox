---
nrhp_ref: '91001575'
nrhp_refs_all:
- '91001575'
name: Elsinore Theater
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 170 High St. SE.
gers_id: 26832b7e-2137-4c57-89da-779287863dcd
status: finished
publishable: true
held_reason: null
lon: -123.03697449999999
lat: 44.938863455555556
eave_height_m: 13.2
total_height_m: 19.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001575
  review: pipeline/manual-review/91001575-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint west edge 21.5m vs text frontage >70ft (21.3m); depth ~40m auditorium.
    Fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91001575.py
model_file: models/oregon/marion/models-by-gers/26832b7e-2137-4c57-89da-779287863dcd.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03697449999999
  lat: 44.938863455555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000076f59cf5ac25ec016bb229d26784640a958eb7a58c25ec0e21236f22f784640ee6b6e965cc25ec0c95466ef31784640a1866f615dc25ec0c42dd5bb2e78464041953f845dc25ec05ff29ab22e7846403ec5162763c25ec0e10cfe7e31784640672783a364c25ec05bcb097f2b78464088f94dbc5ec25ec098c1189128784640076f59cf5ac25ec016bb229d26784640
  bbox:
  - -123.0373925
  - 44.9386784
  - -123.0366504
  - 44.9390239
  index_anchor_offset_m: 4.68
---

# 91001575 — Elsinore Theater

170 High St. SE., Salem, Marion County, Oregon.

Status **finished**. GERS `26832b7e-2137-4c57-89da-779287863dcd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001575.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint west edge 21.5m vs text frontage >70ft (21.3m); depth ~40m auditorium. Fit good.

## Gaps

- Trefoil/art-glass detail simplified to arched panels; vertical sign removed in 1962 storm not modelled; depth composed within footprint

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
