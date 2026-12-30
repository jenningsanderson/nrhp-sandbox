---
nrhp_ref: '89000114'
nrhp_refs_all:
- '89000114'
name: Oregon Portland Cement Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 111 SE Madison
gers_id: 61a95a63-3dae-472f-9154-9c7b06051b22
status: finished
publishable: true
held_reason: null
lon: -122.66445378333333
lat: 45.51318628333333
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000114
  review: pipeline/manual-review/89000114-REVIEW.md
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
source_script: pipeline/manual/89000114.py
model_file: models/oregon/multnomah/models-by-gers/61a95a63-3dae-472f-9154-9c7b06051b22.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66445378333333
  lat: 45.51318628333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000008d63247b84aa5ec002dfc897abc146404586b07584aa5ec0d9e49590b4c146405cc246fe85aa5ec003644392b4c1464090e0a18389aa5ec0eb217596b4c14640d7bd158989aa5ec0a8db7e9eabc146408d63247b84aa5ec002dfc897abc14640
  bbox:
  - -122.6646445
  - 45.5130491
  - -122.6643347
  - 45.5133236
  index_anchor_offset_m: 2.79
---

# 89000114 — Oregon Portland Cement Building

111 SE Madison, Portland, Multnomah County, Oregon.

Status **finished**. GERS `61a95a63-3dae-472f-9154-9c7b06051b22`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000114.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
