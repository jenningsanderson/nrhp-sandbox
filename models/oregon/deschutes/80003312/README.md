---
nrhp_ref: '80003312'
nrhp_refs_all:
- '80003312'
name: New Redmond Hotel
state: oregon
county: Deschutes
county_slug: deschutes
city: Redmond
address: 521 S. 6th St.
gers_id: 1621c7fb-3ac6-42d2-8620-61869a360fbf
status: finished
publishable: true
held_reason: null
lon: -121.1744997
lat: 44.27232094
eave_height_m: 12.4
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003312
  review: pipeline/manual-review/80003312-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: shopfront glazing added, portal/broken parapet rescaled,
    azimuth to 6th St front'
sculpt: sculpt.py
source_script: pipeline/manual/80003312.py
model_file: models/oregon/deschutes/models-by-gers/1621c7fb-3ac6-42d2-8620-61869a360fbf.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.1744997
  lat: 44.27232094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000000ff5166a284b5ec0da92b0cae0224640d6afcff72e4b5ec093cc45d7e0224640d6afcff72e4b5ec0f9c2bf63d3224640fd892540284b5ec0f994ad3fd32246400ff5166a284b5ec0da92b0cae0224640
  bbox:
  - -121.1747417
  - 44.2720718
  - -121.1743317
  - 44.2724866
  index_anchor_offset_m: 5.46
---

# 80003312 — New Redmond Hotel

521 S. 6th St., Redmond, Deschutes County, Oregon.

Status **finished**. GERS `1621c7fb-3ac6-42d2-8620-61869a360fbf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003312.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: shopfront glazing added, portal/broken parapet rescaled, azimuth to 6th St front
