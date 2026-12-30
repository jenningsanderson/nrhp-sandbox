---
nrhp_ref: 06000095
nrhp_refs_all:
- 06000095
name: Sisters High School
state: oregon
county: Deschutes
county_slug: deschutes
city: Sisters
address: 115 N. Locust St.
gers_id: 65454865-2efb-41c8-86a9-549050f873b8
status: finished
publishable: true
held_reason: null
lon: -121.54439718888888
lat: 44.29092678888889
eave_height_m: 4.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000095
  review: pipeline/manual-review/06000095-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/06000095.py
model_file: models/oregon/deschutes/models-by-gers/65454865-2efb-41c8-86a9-549050f873b8.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.54439718888888
  lat: 44.29092678888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000742e200fd8625ec0340e9a023e25464055b07c4cda625ec0f8510dfb3d254640bad4ad43da625ec007b64ab038254640ab0bd352d4625ec0fbab6cc43825464046e7a15bd4625ec04b7e7a223e2546402769fe98d6625ec010c2ed1a3e25464051e8ab9ad6625ec0d447e00f3f254640680d3911d8625ec057cad70a3f254640742e200fd8625ec0340e9a023e254640
  bbox:
  - -121.5445739
  - 44.2907925
  - -121.5442092
  - 44.290987
  index_anchor_offset_m: 5.8
---

# 06000095 — Sisters High School

115 N. Locust St., Sisters, Deschutes County, Oregon.

Status **finished**. GERS `65454865-2efb-41c8-86a9-549050f873b8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000095.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
