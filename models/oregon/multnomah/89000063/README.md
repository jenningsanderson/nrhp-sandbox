---
nrhp_ref: '89000063'
nrhp_refs_all:
- '89000063'
name: Gilliland, Lewis T., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2229 NE Brazee
gers_id: d14dcd45-7f13-4842-b044-9827c628e40c
status: finished
publishable: true
held_reason: null
lon: -122.64250735333333
lat: 45.54074511333333
eave_height_m: 5.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000063
  review: pipeline/manual-review/89000063-REVIEW.md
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
source_script: pipeline/manual/89000063.py
model_file: models/oregon/multnomah/models-by-gers/d14dcd45-7f13-4842-b044-9827c628e40c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64250735333333
  lat: 45.54074511333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000002c616d8c1da95ec007e45cd438c54640c120448d1da95ec00654eef439c54640b4c876be1fa95ec048156af239c546401f09a0bd1fa95ec0c5f4ceb238c54640b3f0506f21a95ec007b64ab038c54640f5b1cc6c21a95ec03e1d346035c54640d8b5622420a95ec0689ce16135c54640a215ce2420a95ec0738c1a0236c54640e466b8011fa95ec09d0bc80336c546404fa7e1001fa95ec09dc9480735c546409dd497a51da95ec0c748f60835c546409dd497a51da95ec00333953435c546403fe603021da95ec097f26b3535c5464033c51c041da95ec007e45cd438c546402c616d8c1da95ec007e45cd438c54640
  bbox:
  - -122.6426657
  - 45.5406808
  - -122.6423955
  - 45.5408312
  index_anchor_offset_m: 1.95
---

# 89000063 — Gilliland, Lewis T., House

2229 NE Brazee, Portland, Multnomah County, Oregon.

Status **finished**. GERS `d14dcd45-7f13-4842-b044-9827c628e40c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
