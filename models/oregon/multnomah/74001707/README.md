---
nrhp_ref: '74001707'
nrhp_refs_all:
- '74001707'
name: First National Bank
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 401 SW 5th Ave.
gers_id: 48f0acf4-6662-49bb-8a68-d297b4bf2763
status: finished
publishable: true
held_reason: null
lon: -122.6769673
lat: 45.520725719999994
eave_height_m: 15.8
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001707
  review: pipeline/manual-review/74001707-REVIEW.md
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
source_script: pipeline/manual/74001707.py
model_file: models/oregon/multnomah/models-by-gers/48f0acf4-6662-49bb-8a68-d297b4bf2763.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6769673
  lat: 45.520725719999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000010ff55ec54ab5ec0ae3c92dcabc2464003d59a4157ab5ec0ac414e4ea3c246403cbb213251ab5ec084a0fe0ea0c2464049e5dcdc4eab5ec0869b429da8c2464010ff55ec54ab5ec0ae3c92dcabc24640
  bbox:
  - -122.6772007
  - 45.5205096
  - -122.6766884
  - 45.5208698
  index_anchor_offset_m: 4.36
---

# 74001707 — First National Bank

401 SW 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `48f0acf4-6662-49bb-8a68-d297b4bf2763`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001707.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
