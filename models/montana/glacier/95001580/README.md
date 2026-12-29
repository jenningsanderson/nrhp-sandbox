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
lon: -113.36598236399999
lat: 48.48837970400007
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
