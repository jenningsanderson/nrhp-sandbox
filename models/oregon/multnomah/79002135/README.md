---
nrhp_ref: '79002135'
nrhp_refs_all:
- '79002135'
name: Kerr, Albertina, Nursery
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 424 NE 22nd Ave.
gers_id: 73b5a1a6-7ab3-4a12-aff7-51dbecbdaa64
status: finished
publishable: true
held_reason: null
lon: -122.64297564615384
lat: 45.526140007692305
eave_height_m: 7.7
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002135
  review: pipeline/manual-review/79002135-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002135.py
model_file: models/oregon/multnomah/models-by-gers/73b5a1a6-7ab3-4a12-aff7-51dbecbdaa64.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64297564615384
  lat: 45.526140007692305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000070f2b62d25a95ec0c0d600005bc346407c139e2b25a95ec077c2a6295dc34640f8b880e126a95ec036012b2c5dc3464063f9a9e026a95ec0ee7c3f355ec34640bbdc161b29a95ec0d63a71395ec346408037932529a95ec0a094ff7f52c346409fcc3ffa26a95ec0b8d6cd7b52c346403fadfdf826a95ec0ff0cca8f53c34640f38bb73a25a95ec0ac0e6f8c53c34640ffac9e3825a95ec0febedaac55c34640a519e65f26a95ec0283e88ae55c34640289cdd5a26a95ec0e955ae015bc3464070f2b62d25a95ec0c0d600005bc34640
  bbox:
  - -122.6431364
  - 45.5259547
  - -122.6428937
  - 45.526313
  index_anchor_offset_m: 5.91
---

# 79002135 — Kerr, Albertina, Nursery

424 NE 22nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `73b5a1a6-7ab3-4a12-aff7-51dbecbdaa64`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002135.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
