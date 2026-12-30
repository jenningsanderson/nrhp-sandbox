---
nrhp_ref: '13000311'
nrhp_refs_all:
- '13000311'
name: Hobson--Gehlen General Merchandise Store
state: oregon
county: Marion
county_slug: marion
city: Stayton
address: 189 N. 2nd Ave.
gers_id: 8e1afe2c-5c88-4812-959d-47157e1ef044
status: finished
publishable: true
held_reason: null
lon: -122.79365915454545
lat: 44.7965351
eave_height_m: 6.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000311
  review: pipeline/manual-review/13000311-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/13000311.py
model_file: models/oregon/marion/models-by-gers/8e1afe2c-5c88-4812-959d-47157e1ef044.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.79365915454545
  lat: 44.7965351
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000001b9bc2efcbb25ec040b2ca96f6654640a9216063cdb25ec0e7ae809df6654640bb5e3f69cdb25ec006161b4ef4654640e43911b3cdb25ec03095c84ff4654640f676f0b8cdb25ec0efc517edf1654640d6cff643c7b25ec0439660ccf16546402fd3403dc7b25ec0ee015f76f46546409378d4f3c9b25ec03bfbca83f4654640abbaa2efc9b25ec04128942af6654640af5a99f0cbb25ec03b23a534f66546401b9bc2efcbb25ec040b2ca96f6654640
  bbox:
  - -122.7938063
  - 44.7964416
  - -122.7934106
  - 44.7965886
  index_anchor_offset_m: 7.12
---

# 13000311 — Hobson--Gehlen General Merchandise Store

189 N. 2nd Ave., Stayton, Marion County, Oregon.

Status **finished**. GERS `8e1afe2c-5c88-4812-959d-47157e1ef044`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
