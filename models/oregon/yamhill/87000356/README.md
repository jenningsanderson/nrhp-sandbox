---
nrhp_ref: '87000356'
nrhp_refs_all:
- '87000356'
name: Foster Oil Company
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 216 Ferry St.
gers_id: 353a4055-7be5-4c5b-9273-c835da84869d
status: finished
publishable: true
held_reason: null
lon: -123.07497608571428
lat: 45.22089245714285
eave_height_m: 3.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000356
  review: pipeline/manual-review/87000356-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: garage door added, porte-cochere retained, azimuth to
    office front'
sculpt: sculpt.py
source_script: pipeline/manual/87000356.py
model_file: models/oregon/yamhill/models-by-gers/353a4055-7be5-4c5b-9273-c835da84869d.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07497608571428
  lat: 45.22089245714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000007000000f7c14362ccc45ec06bda20ee459c464027497c93cbc45ec03657cd73449c4640b64eb747cac45ec0362383dc459c46404a928c41ccc45ec0e6d5ef78499c464055aa9f92cec45ec0f9d687f5469c464091df9167cdc45ec0e9e797d2449c4640f7c14362ccc45ec06bda20ee459c4640
  bbox:
  - -123.0751082
  - 45.220839
  - -123.0748462
  - 45.2209922
  index_anchor_offset_m: 6.8
---

# 87000356 — Foster Oil Company

216 Ferry St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `353a4055-7be5-4c5b-9273-c835da84869d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000356.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: garage door added, porte-cochere retained, azimuth to office front
