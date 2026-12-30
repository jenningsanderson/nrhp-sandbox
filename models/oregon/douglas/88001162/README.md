---
nrhp_ref: '88001162'
nrhp_refs_all:
- '88001162'
name: First Presbyterian Church of Roseburg
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 823 SE Lane St.
gers_id: 4497c044-e128-4511-8b73-53cedea42372
status: finished
publishable: true
held_reason: null
lon: -123.34578351111112
lat: 43.206882155555554
eave_height_m: 7.8
total_height_m: 13.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001162
  review: pipeline/manual-review/88001162-REVIEW.md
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
source_script: pipeline/manual/88001162.py
model_file: models/oregon/douglas/models-by-gers/4497c044-e128-4511-8b73-53cedea42372.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34578351111112
  lat: 43.206882155555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000cd83aa871ed65ec031314c5c7d9a454060c1470e22d65ec06b573211809a454017de9b9523d65ec0d8333ad67b9a4540e26b19ba23d65ec02d66df707a9a45405943f34a23d65ec0aaa16879799a4540244d727621d65ec0abd5b210789a45406c1679a320d65ec093c1f638789a4540dea3480820d65ec06984c833799a4540cd83aa871ed65ec031314c5c7d9a4540
  bbox:
  - -123.3459306
  - 43.2067891
  - -123.3456134
  - 43.2070333
  index_anchor_offset_m: 5.17
---

# 88001162 — First Presbyterian Church of Roseburg

823 SE Lane St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `4497c044-e128-4511-8b73-53cedea42372`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001162.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Tower plan positions approximated from footprint vertices/edges + photos; stained-glass leading not modelled
- Render1 check: tower/hip proportions vs photo

## Judge / review summary

independentReview: recorded (separate agent)
