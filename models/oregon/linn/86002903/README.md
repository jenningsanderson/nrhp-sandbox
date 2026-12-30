---
nrhp_ref: '86002903'
nrhp_refs_all:
- '86002903'
name: Wesely, Joseph, House and Barn
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 38712 OR 226
gers_id: 42befd6d-168d-4ba5-a39a-961872e02073
status: finished
publishable: true
held_reason: null
lon: -122.84903651428571
lat: 44.69730651428572
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002903
  review: pipeline/manual-review/86002903-REVIEW.md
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
source_script: pipeline/manual/86002903.py
model_file: models/oregon/linn/models-by-gers/42befd6d-168d-4ba5-a39a-961872e02073.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.84903651428571
  lat: 44.69730651428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000741717fd57b65ec0cdf401374159464098384dfa56b65ec0b5b2333b415946407ada86f656b65ec0da0418963f594640223fd12b54b65ec0923eada23f594640f3ba343454b65ec0a82c5448435946402635b40158b65ec07275b63643594640741717fd57b65ec0cdf4013741594640
  bbox:
  - -122.8491215
  - 44.697253
  - -122.8488874
  - 44.6973658
  index_anchor_offset_m: 3.89
---

# 86002903 — Wesely, Joseph, House and Barn

38712 OR 226, Scio, Linn County, Oregon.

Status **finished**. GERS `42befd6d-168d-4ba5-a39a-961872e02073`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002903.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
