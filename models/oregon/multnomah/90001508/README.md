---
nrhp_ref: '90001508'
nrhp_refs_all:
- '90001508'
name: Heintz, Albert, Oscar, and Linda, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2556 SW Vista Ave.
gers_id: 937b85e1-e6cd-4984-953d-9ddf3e47c552
status: finished
publishable: true
held_reason: null
lon: -122.70168586923077
lat: 45.50825450000001
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001508
  review: pipeline/manual-review/90001508-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001508.py
model_file: models/oregon/multnomah/models-by-gers/937b85e1-e6cd-4984-953d-9ddf3e47c552.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70168586923077
  lat: 45.50825450000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000cb845feae7ac5ec0e0675c3810c146407da2fceee7ac5ec0d471eb2411c146405f419ab1e8ac5ec0f15c84ce10c146406b5fe575e9ac5ec0039a63d410c1464035a84764e9ac5ec0047289230fc14640539044d4e9ac5ec087f4801e0fc146401702caf0e9ac5ec0581af8510dc14640cada4bbfe9ac5ec04ed4d2dc0ac146401eb1cc11e8ac5ec0a7052ffa0ac1464071af2715e8ac5ec041b04fa50bc146403181b630e6ac5ec0ad4c9dec0bc1464055127e4ee6ac5ec04b7a731310c14640cb845feae7ac5ec0e0675c3810c14640
  bbox:
  - -122.7017786
  - 45.508144
  - -122.7015497
  - 45.5083357
  index_anchor_offset_m: 1.89
---

# 90001508 — Heintz, Albert, Oscar, and Linda, House

2556 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `937b85e1-e6cd-4984-953d-9ddf3e47c552`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001508.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
