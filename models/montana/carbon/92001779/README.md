---
nrhp_ref: '92001779'
nrhp_refs_all:
- '92001779'
name: Fromberg Opera House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: Jct. of Harley Ave. and C St.
gers_id: 5a8b41df-3ec6-452b-b9c7-ddb12061d276
status: finished
publishable: true
held_reason: null
lon: -108.90738691428571
lat: 45.39306372857143
eave_height_m: 4.63
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001779
  review: pipeline/manual-review/92001779-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Independent review recorded in judge_summary but no verdict or rubric scores; sculpting
    package verdict UNJUDGED (no JUDGE.md). Status field is separate.
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Stepped west footprint edge retained as-is; plan otherwise matches rectangular hall
    with south show gable in photos.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001779.py
model_file: models/montana/carbon/models-by-gers/5a8b41df-3ec6-452b-b9c7-ddb12061d276.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90738691428571
  lat: 45.39306372857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000700000061f5ec5e133a5bc031ff32294fb24640c6191e56133a5bc02c62d8614cb24640fd4f59a8103a5bc0cd599f724cb246403923efc1103a5bc0108c289254b246402667727b133a5bc07094618154b24640bb0f406a133a5bc09c3f5c284fb2464061f5ec5e133a5bc031ff32294fb24640
  bbox:
  - -108.9074391
  - 45.392956
  - -108.9072667
  - 45.3932059
  index_anchor_offset_m: 9.63
---

# 92001779 — Fromberg Opera House

Jct. of Harley Ave. and C St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `5a8b41df-3ec6-452b-b9c7-ddb12061d276`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001779.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Stepped west footprint edge retained as-is; plan otherwise matches rectangular hall with south show gable in photos.

## Gaps

- Shingle pattern in gables rendered as dark shingle field, individual scallop/diamond pattern and Legion emblem not modelled
- Cut rafter/purlin tails, beaded soffits and eyelet window trim omitted
- Stucco-over-clapboard patches not shown; original south entry (stuccoed over) omitted

## Judge / review summary

independentReview: recorded (separate agent)
