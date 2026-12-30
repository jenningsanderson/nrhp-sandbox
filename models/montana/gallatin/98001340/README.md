---
nrhp_ref: '98001340'
nrhp_refs_all:
- '98001340'
name: Airway Radio Station
state: montana
county: Gallatin
county_slug: gallatin
city: Three Forks
address: Pogreba Field--Three Forks Airport
gers_id: fa8697f8-b6d2-401f-b2b4-bbd16d58129c
status: finished
publishable: true
held_reason: null
lon: -111.56327684
lat: 45.88489086
eave_height_m: 2.95
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001340
  review: pipeline/manual-review/98001340-REVIEW.md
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
  footprint_mismatch: Footprint 8.6x8.6m/38m2 diamond vs text 4.3x5.5m + 2.0x3.0m wing (~30m2); polygon
    oversized/rotated SE-facing as text. Overture h1.46 rejected, ridge 4.75 from photo proportions.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98001340.py
model_file: models/montana/gallatin/models-by-gers/fa8697f8-b6d2-401f-b2b4-bbd16d58129c.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.56327684
  lat: 45.88489086
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000009a0986730de45bc0e3a029e043f14640f4ca50700ce45bc0252026e142f14640adf078a40be45bc00dd81f7244f14640532faea70ce45bc0cb58237145f146409a0986730de45bc0e3a029e043f14640
  bbox:
  - -111.563321
  - 45.8848535
  - -111.5632106
  - 45.8849317
  index_anchor_offset_m: 13.03
---

# 98001340 — Airway Radio Station

Pogreba Field--Three Forks Airport, Three Forks, Gallatin County, Montana.

Status **finished**. GERS `fa8697f8-b6d2-401f-b2b4-bbd16d58129c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001340.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 8.6x8.6m/38m2 diamond vs text 4.3x5.5m + 2.0x3.0m wing (~30m2); polygon oversized/rotated SE-facing as text. Overture h1.46 rejected, ridge 4.75 from photo proportions.

## Gaps

- '3 Forks' roof lettering not modeled
- Wing placement on NE gable end from photo p3; footprint may already include wing, so wing may double-count area - flagged
- Fanlight glazing simplified to arched glass

## Judge / review summary

independentReview: recorded (separate agent)
