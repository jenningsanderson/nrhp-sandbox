---
nrhp_ref: '03000073'
nrhp_refs_all:
- '03000073'
name: Martin, George W. and Hannah,--John B. and Minnie Hosford House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2004 NE 9th Ave.
gers_id: 953438d0-deda-4086-a698-4d8d3178ff97
status: finished
publishable: true
held_reason: null
lon: -122.65626871538461
lat: 45.537036846153846
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000073
  review: pipeline/manual-review/03000073-REVIEW.md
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
source_script: pipeline/manual/03000073.py
model_file: models/oregon/multnomah/models-by-gers/953438d0-deda-4086-a698-4d8d3178ff97.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65626871538461
  lat: 45.537036846153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000002a0f1ce1fea95ec06f0f4240bec44640bfcef2e1fea95ec0fd67cd8fbfc44640beb1b15c00aa5ec0d4e81f8ebfc44640beb1b15c00aa5ec07a5b9f28bfc446405223997a02aa5ec0bc1c1b26bfc4464028a4eb7802aa5ec04c3f975fbcc446407028d76f01aa5ec076be4461bcc446407028d76f01aa5ec070010ddbbbc446406b85443500aa5ec09a80badcbbc446406b85443500aa5ec02392d739bcc44640d167f62fffa95ec04c11853bbcc4464030873831ffa95ec0da4f6b3fbec446402a0f1ce1fea95ec06f0f4240bec44640
  bbox:
  - -122.6564013
  - 45.5369829
  - -122.6561816
  - 45.537096
  index_anchor_offset_m: 2.71
---

# 03000073 — Martin, George W. and Hannah,--John B. and Minnie Hosford House

2004 NE 9th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `953438d0-deda-4086-a698-4d8d3178ff97`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000073.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
