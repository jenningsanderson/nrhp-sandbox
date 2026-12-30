---
nrhp_ref: 05000638
nrhp_refs_all:
- 05000638
name: Watson--Price Farmstead
state: oregon
county: Benton
county_slug: benton
city: Philomath
address: 23380 Hoskins Rd.
gers_id: 8083e061-9ae9-4fc9-8b8c-495b78f1690b
status: finished
publishable: true
held_reason: null
lon: -123.44750042857143
lat: 44.67264672857143
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000638
  review: pipeline/manual-review/05000638-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000638.py
model_file: models/oregon/benton/models-by-gers/8083e061-9ae9-4fc9-8b8c-495b78f1690b.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.44750042857143
  lat: 44.67264672857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f97c3958a4dc5ec02fb8301c195646408e0b62fba4dc5ec017766220195646404029ffffa4dc5ec089c1b28817564640bfc980fda1dc5ec0530a157717564640300f99f2a1dc5ec04bdf104f1b5646401de0ee51a4dc5ec099d87c5c1b564640f97c3958a4dc5ec02fb8301c19564640
  bbox:
  - -123.4475708
  - 44.6725911
  - -123.4473845
  - 44.67271
  index_anchor_offset_m: 4.61
---

# 05000638 — Watson--Price Farmstead

23380 Hoskins Rd., Philomath, Benton County, Oregon.

Status **finished**. GERS `8083e061-9ae9-4fc9-8b8c-495b78f1690b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000638.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
