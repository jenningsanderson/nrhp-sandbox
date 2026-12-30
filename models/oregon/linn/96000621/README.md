---
nrhp_ref: '96000621'
nrhp_refs_all:
- '96000621'
name: Baker, Hiram, House
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: 515 E. Grant St.
gers_id: d6d7014a-1315-4e8b-8b0c-59707c7b3512
status: finished
publishable: true
held_reason: null
lon: -122.89933271428572
lat: 44.538365428571424
eave_height_m: 5.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000621
  review: pipeline/manual-review/96000621-REVIEW.md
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
source_script: pipeline/manual/96000621.py
model_file: models/oregon/linn/models-by-gers/d6d7014a-1315-4e8b-8b0c-59707c7b3512.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.89933271428572
  lat: 44.538365428571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000a5f622da8eb95ec0475854c4e94446401650a8a78fb95ec017d4b7cce9444640ce893db48fb95ec0e3fa777de6444640be6c3b6d8db95ec072874d64e644464035b742588db95ec0c345eee9ea444640bd38f1d58eb95ec0643db5faea444640a5f622da8eb95ec0475854c4e9444640
  bbox:
  - -122.899396
  - 44.538281
  - -122.899252
  - 44.538421
  index_anchor_offset_m: 3.53
---

# 96000621 — Baker, Hiram, House

515 E. Grant St., Lebanon, Linn County, Oregon.

Status **finished**. GERS `d6d7014a-1315-4e8b-8b0c-59707c7b3512`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000621.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
