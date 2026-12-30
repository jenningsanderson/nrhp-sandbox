---
nrhp_ref: '100003459'
nrhp_refs_all:
- '100003459'
name: McDonald, Daniel C. and Katie A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2944 NE Couch St.
gers_id: 317390ba-668c-44c2-adc0-37984b824d4b
status: finished
publishable: true
held_reason: null
lon: -122.63495723999999
lat: 45.52341748
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003459.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003459.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003459
  review: pipeline/manual-review/100003459-REVIEW.md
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
source_script: pipeline/manual/100003459.py
model_file: models/oregon/multnomah/models-by-gers/317390ba-668c-44c2-adc0-37984b824d4b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63495723999999
  lat: 45.52341748
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b94ec873a2a85ec007f7b990fdc24640bf6ac07ba2a85ec00bbcee0802c346405f73582ba4a85ec0f97e0f0302c3464023b7cb23a4a85ec0f5b9da8afdc24640b94ec873a2a85ec007f7b990fdc24640
  bbox:
  - -122.6350201
  - 45.5233625
  - -122.6349153
  - 45.5234996
  index_anchor_offset_m: 1.7
---

# 100003459 — McDonald, Daniel C. and Katie A., House

2944 NE Couch St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `317390ba-668c-44c2-adc0-37984b824d4b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003459.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
