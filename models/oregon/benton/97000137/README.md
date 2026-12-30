---
nrhp_ref: '97000137'
nrhp_refs_all:
- '97000137'
name: Willamette Valley and Coast Railroad Depot-- Corvallis
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 500 S. W. 7th St.
gers_id: e41093c5-873c-44f1-b3c5-32946330eeba
status: finished
publishable: true
held_reason: null
lon: -123.26750682857143
lat: 44.561369
eave_height_m: 6.1
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000137
  review: pipeline/manual-review/97000137-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000137.py
model_file: models/oregon/benton/models-by-gers/e41093c5-873c-44f1-b3c5-32946330eeba.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26750682857143
  lat: 44.561369
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000bbed42731dd15ec0e4e3c924d9474640d906ee401dd15ec00830760cd9474640ceba90581cd15ec05f0dabd3dc474640e8d2646b22d15ec05ed328c9df4746400057b26323d15ec08417d8bedb47464092859e831dd15ec06105aee1d8474640bbed42731dd15ec0e4e3c924d9474640
  bbox:
  - -123.267785
  - 44.5613062
  - -123.2673551
  - 44.5615169
  index_anchor_offset_m: 6.77
---

# 97000137 — Willamette Valley and Coast Railroad Depot-- Corvallis

500 S. W. 7th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `e41093c5-873c-44f1-b3c5-32946330eeba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000137.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Siding colour inferred from B&W photos; scrolled rafter tails/brackets simplified; heights estimated; independent review removed invented S freight windows, added S freight doors/canopy/brick chimneys, 3N+1S depot doors
- Render1/2 iteration in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)
