---
nrhp_ref: '80003329'
nrhp_refs_all:
- '80003329'
name: Rogue Elk Hotel
state: oregon
county: Jackson
county_slug: jackson
city: Trail
address: 27390 OR 62
gers_id: 1ac6a91c-917b-4a50-bb43-c9496b366e78
status: finished
publishable: true
held_reason: null
lon: -122.758044
lat: 42.6620222
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003329
  review: pipeline/manual-review/80003329-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: 2-level veranda widened to 4x26ft columns/photo, balcony
    slab and front gable rescaled, azimuth to veranda front'
sculpt: sculpt.py
source_script: pipeline/manual/80003329.py
model_file: models/oregon/jackson/models-by-gers/1ac6a91c-917b-4a50-bb43-c9496b366e78.gltf
index: models/oregon/jackson/index.yaml
---

# 80003329 — Rogue Elk Hotel

27390 OR 62, Trail, Jackson County, Oregon.

Status **finished**. GERS `1ac6a91c-917b-4a50-bb43-c9496b366e78`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: 2-level veranda widened to 4x26ft columns/photo, balcony slab and front gable rescaled, azimuth to veranda front
