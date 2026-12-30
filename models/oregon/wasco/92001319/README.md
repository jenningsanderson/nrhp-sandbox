---
nrhp_ref: '92001319'
nrhp_refs_all:
- '92001319'
name: French, Edward, House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 515 Liberty St.
gers_id: b6c14548-4f8a-492c-9b61-992097ee5f5c
status: finished
publishable: true
held_reason: null
lon: -121.18741204999999
lat: 45.60119279
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001319
  review: pipeline/manual-review/92001319-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001319.py
model_file: models/oregon/wasco/models-by-gers/b6c14548-4f8a-492c-9b61-992097ee5f5c.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18741204999999
  lat: 45.60119279
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a0000006c1beb87fd4b5ec08b76700bf1cc4640baa4c574fc4b5ec0dd820074f3cc46400da0843efd4b5ec05feb5223f4cc464031d52714fd4b5ec0127c1d82f4cc4640d1ddbfc3fe4b5ec0b23f9afbf5cc46403cbc8c07004c5ec034322317f7cc464071b5a915014c5ec071e07ab9f4cc46401814bcd7ff4b5ec0002bd1a3f3cc4640715c2107004c5ec0bfdf1e3af3cc46406c1beb87fd4b5ec08b76700bf1cc4640
  bbox:
  - -121.1875662
  - 45.6011061
  - -121.1872837
  - 45.6012906
  index_anchor_offset_m: 0.07
---

# 92001319 — French, Edward, House

515 Liberty St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `b6c14548-4f8a-492c-9b61-992097ee5f5c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001319.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
