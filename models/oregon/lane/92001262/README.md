---
nrhp_ref: '92001262'
nrhp_refs_all:
- '92001262'
name: Patterson--Stratton House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1605 Pearl St.
gers_id: d0919f44-db8d-4323-be6b-aac80cfa300c
status: finished
publishable: true
held_reason: null
lon: -123.0893776
lat: 44.04203835714286
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001262
  review: pipeline/manual-review/92001262-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001262.py
model_file: models/oregon/lane/models-by-gers/d0919f44-db8d-4323-be6b-aac80cfa300c.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0893776
  lat: 44.04203835714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000009c645012b7c55ec0b18630236105464060014c19b8c55ec0ab81412d610546407227220db8c55ec0f7b6f4c363054640246afd88bac55ec0682a1fdd630546404d00b49cbac55ec08d6eced25f05464043610619b7c55ec0220093af5f0546409c645012b7c55ec0b186302361054640
  bbox:
  - -123.0895149
  - 44.0419826
  - -123.0892988
  - 44.0421101
  index_anchor_offset_m: 5.68
---

# 92001262 — Patterson--Stratton House

1605 Pearl St., Eugene, Lane County, Oregon.

Status **finished**. GERS `d0919f44-db8d-4323-be6b-aac80cfa300c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001262.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
