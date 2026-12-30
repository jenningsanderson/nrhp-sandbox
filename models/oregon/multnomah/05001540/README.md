---
nrhp_ref: '05001540'
nrhp_refs_all:
- '05001540'
name: Miller, Fred O., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2339 NE Thompson St.
gers_id: 79e13f61-5898-4db3-a399-30116867894b
status: finished
publishable: true
held_reason: null
lon: -122.64151915789475
lat: 45.53919686315789
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001540.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001540.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001540
  review: pipeline/manual-review/05001540-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05001540.py
model_file: models/oregon/multnomah/models-by-gers/79e13f61-5898-4db3-a399-30116867894b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64151915789475
  lat: 45.53919686315789
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000fe1076e50ea95ec08b40ab8207c54640995cd60e10a95ec0a382797e07c54640b09ea40a10a95ec0f23f9e0205c54640ce3eea0a11a95ec09e4143ff04c5464045a0fa0711a95ec08d0a9c6c03c546408d3bef1010a95ec04c49206f03c5464063bc410f10a95ec02288f37002c5464075e5b33c0fa95ec0e1c6777302c5464016c6713b0fa95ec0b25c80c701c546401d2dbdec0da95ec09a1ab2cb01c54640b1ec93ed0da95ec03acac16c02c54640f38299000da95ec08ec81c7002c54640bee204010da95ec03a54f8d802c546406b436a7f0ca95ec064d3a5da02c54640b220de840ca95ec0e5773f1306c546401d0247020da95ec0bbf8911106c54640b2c11d030da95ec0f139668f06c54640d591c8e30ea95ec0dffc868906c54640fe1076e50ea95ec08b40ab8207c54640
  bbox:
  - -122.6416652
  - 45.5391168
  - -122.6413878
  - 45.5392917
  index_anchor_offset_m: 0.85
---

# 05001540 — Miller, Fred O., House

2339 NE Thompson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `79e13f61-5898-4db3-a399-30116867894b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001540.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
