---
nrhp_ref: '90000372'
nrhp_refs_all:
- '90000372'
name: Driver, E. Raymond, House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 4140 Old Stage Rd.
gers_id: 8fad5d16-3f00-4d80-948f-16b9162b0cdf
status: finished
publishable: true
held_reason: null
lon: -122.9564445904762
lat: 42.37763395714286
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000372
  review: pipeline/manual-review/90000372-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000372.py
model_file: models/oregon/jackson/models-by-gers/8fad5d16-3f00-4d80-948f-16b9162b0cdf.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.9564445904762
  lat: 42.37763395714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000d1b6f52e39bd5ec02dfbbf3456304540deb29eb536bd5ec064ecdf5053304540797764ac36bd5ec005e4a6615330454079bf1b1c36bd5ec029780ab95230454091a5c5cf35bd5ec094707c4853304540689f7d9b34bd5ec029649de0513045401ba9adc733bd5ec0e79ce96f53304540a9a514cf34bd5ec04643c6a354304540c74b924234bd5ec069ff03ac5530454050d0dcf934bd5ec03f94c3825630454068cd8fbf34bd5ec0689da7f056304540a9fe9cdd35bd5ec0cd76853e58304540568d148035bd5ec0e49eaeee58304540267ca5e235bd5ec08b259b6159304540974bf44336bd5ec0cd00bcaa58304540ea8bce4337bd5ec05b2b35d65930454037267acf37bd5ec061eea4cf583045406cdd17e137bd5ec0eaa39de4583045402bd4e47338bd5ec0a36da1d057304540013e2e6038bd5ec0f138fbb957304540d1b6f52e39bd5ec02dfbbf3456304540
  bbox:
  - -122.9566152
  - 42.3774987
  - -122.9562854
  - 42.3777416
  index_anchor_offset_m: 2.09
---

# 90000372 — Driver, E. Raymond, House

4140 Old Stage Rd., Central Point, Jackson County, Oregon.

Status **finished**. GERS `8fad5d16-3f00-4d80-948f-16b9162b0cdf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000372.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Guest house separate not modelled; shutters omitted
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
