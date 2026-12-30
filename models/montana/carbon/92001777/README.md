---
nrhp_ref: '92001777'
nrhp_refs_all:
- '92001777'
name: Baldwin Building
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: Jct. of W. River St. and Harley Ave.
gers_id: 5045403b-a070-4b22-9dd2-6f6a12f4c1dc
status: finished
publishable: true
held_reason: null
lon: -108.90798258
lat: 45.39200076
eave_height_m: 3.8
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001777
  review: pipeline/manual-review/92001777-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Independent review recorded in judge_summary but no verdict or rubric scores; sculpting
    package verdict UNJUDGED (no JUDGE.md). Status field is separate.
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'None major: 8.1x32.8m N-S footprint matches long block, narrow south false front
    and long east Harley Ave wall in photos.'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001777.py
model_file: models/montana/carbon/models-by-gers/5045403b-a070-4b22-9dd2-6f6a12f4c1dc.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90798258
  lat: 45.39200076
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000080be88111d3a5bc0df6dde3829b246407ba8c87c1b3a5bc0e572cd2e29b246406338e85c1b3a5bc07b9d79de32b2464033ae13f21c3a5bc075988ae832b2464080be88111d3a5bc0df6dde3829b24640
  bbox:
  - -108.9080242
  - 45.3918818
  - -108.9079201
  - 45.3921786
  index_anchor_offset_m: 17.46
---

# 92001777 — Baldwin Building

Jct. of W. River St. and Harley Ave., Fromberg, Carbon County, Montana.

Status **finished**. GERS `5045403b-a070-4b22-9dd2-6f6a12f4c1dc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001777.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

None major: 8.1x32.8m N-S footprint matches long block, narrow south false front and long east Harley Ave wall in photos.

## Gaps

- False-front/cutaway cant simplified to porch canopy on posts; Greek-fret metal sash strips and molded panels not modelled
- West/north fenestration partly inferred; early west addition under roof extension not separately massed
- Colour from B/W photos: white-painted siding as photographed 1988

## Judge / review summary

independentReview: recorded (separate agent)
