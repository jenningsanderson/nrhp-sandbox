---
nrhp_ref: '77001101'
nrhp_refs_all:
- '77001101'
name: Carter, H. B., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 91 Gresham St.
gers_id: 2fdf0d75-3029-419f-849a-22ed88a6a0b8
status: finished
publishable: true
held_reason: null
lon: -122.71056063636364
lat: 42.19300787272727
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001101
  review: pipeline/manual-review/77001101-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/77001101.py
model_file: models/oregon/jackson/models-by-gers/2fdf0d75-3029-419f-849a-22ed88a6a0b8.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71056063636364
  lat: 42.19300787272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000001a23c8f77bad5ec0d33bcbe2b4184540f0a31af67bad5ec0221395b2b118454069e388b578ad5ec07511f0b5b1184540fea25fb678ad5ec0f717e6a9b31845407b51161978ad5ec08cd7bcaab31845401011ed1978ad5ec0cdee247db518454039bb100679ad5ec0382f4e7cb5184540ce7ae70679ad5ec079324976b61845409e7de5417aad5ec0e4727275b618454009be0e417aad5ec0927a4fe5b41845401a23c8f77bad5ec0d33bcbe2b4184540
  bbox:
  - -122.7106914
  - 42.1929229
  - -122.7104552
  - 42.1930683
  index_anchor_offset_m: 1.25
---

# 77001101 — Carter, H. B., House

91 Gresham St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `2fdf0d75-3029-419f-849a-22ed88a6a0b8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001101.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
