---
nrhp_ref: '95001580'
nrhp_refs_all:
- '95001580'
name: Two Medicine Campground Camptender's Cabin
state: montana
county: Glacier
county_slug: glacier
city: East Glacier
address: Two Medicine Lake, Glacier NP
gers_id: a27149ca-c0c8-434b-8cb3-e41d9ef192ec
status: finished
publishable: true
held_reason: null
lon: -113.36614248000001
lat: 48.4882581
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001580
  review: pipeline/manual-review/95001580-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Rotated-square Overture footprint followed; 74m2 is large for camptender cabin but
    consistent with square plan in text.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/95001580.py
model_file: models/montana/glacier/models-by-gers/a27149ca-c0c8-434b-8cb3-e41d9ef192ec.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.36614248000001
  lat: 48.4882581
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a97bae0070575cc03cbf28417f3e484045a56cec6d575cc05bde0b827d3e4840d462f0306d575cc06c43c5387f3e484003999d456f575cc04d24e2f7803e4840a97bae0070575cc03cbf28417f3e4840
  bbox:
  - -113.3662111
  - 48.4882052
  - -113.3660395
  - 48.4883108
  index_anchor_offset_m: 17.9
---

# 95001580 — Two Medicine Campground Camptender's Cabin

Two Medicine Lake, Glacier NP, East Glacier, Glacier County, Montana.

Status **finished**. GERS `a27149ca-c0c8-434b-8cb3-e41d9ef192ec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001580.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Rotated-square Overture footprint followed; 74m2 is large for camptender cabin but consistent with square plan in text.

## Gaps

- No Overture height; eave/ridge photo proportion
- Front compass: text says south, footprint edge faces SW - building rotated, flagged
- Log truss simplified to posts+beam+king post; saddle-notch log ends not modelled

## Judge / review summary

independentReview: recorded (separate agent)
