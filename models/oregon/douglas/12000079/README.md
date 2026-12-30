---
nrhp_ref: '12000079'
nrhp_refs_all:
- '12000079'
name: Oregon State Soldier's Home Hospital
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 1624 W. Harvard Ave.
gers_id: 75d04cb3-2a69-4bf8-918d-267753814935
status: finished
publishable: true
held_reason: null
lon: -123.36768265555556
lat: 43.213872655555555
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000079
  review: pipeline/manual-review/12000079-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000079.py
model_file: models/oregon/douglas/models-by-gers/75d04cb3-2a69-4bf8-918d-267753814935.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.36768265555556
  lat: 43.213872655555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001307753689d75ec0bd4e8f12609b4540bee204018dd75ec005ed1f555e9b454018a4cffd8bd75ec0cc84baa35a9b454028a4eb7882d75ec08869dfdc5f9b4540cfe2207c83d75ec074d8d880639b4540204839f386d75ec0b0e2546b619b4540562de92887d75ec0f1e54f65629b4540197f918689d75ec016f07c50619b45401307753689d75ec0bd4e8f12609b4540
  bbox:
  - -123.3679812
  - 43.2137036
  - -123.3673384
  - 43.2139741
  index_anchor_offset_m: 4.44
---

# 12000079 — Oregon State Soldier's Home Hospital

1624 W. Harvard Ave., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `75d04cb3-2a69-4bf8-918d-267753814935`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000079.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
