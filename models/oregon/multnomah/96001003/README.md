---
nrhp_ref: '96001003'
nrhp_refs_all:
- '96001003'
name: Morgan Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 720 Washington St., SW
gers_id: 306bfebd-71cb-4b85-bbb6-3c74080fa4f7
status: finished
publishable: true
held_reason: null
lon: -122.67961405000001
lat: 45.5206433
eave_height_m: 28
total_height_m: 29.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001003
  review: pipeline/manual-review/96001003-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001003.py
model_file: models/oregon/multnomah/models-by-gers/306bfebd-71cb-4b85-bbb6-3c74080fa4f7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67961405000001
  lat: 45.5206433
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a00000099e6673483ab5ec062c55f49a8c24640f245d67583ab5ec033ff4355a7c24640daa1abbe84ab5ec0cba2b08ba2c2464084cd4aa47eab5ec0debded539fc246401cea1ca878ab5ec092d0f12c9cc246404be4823378ab5ec0bb7779df9dc246405eb46c5276ab5ec094f947dfa4c24640f62fa41e7dab5ec009f02774a8c246401d6cfb6882ab5ec0cccb063eabc2464099e6673483ab5ec062c55f49a8c24640
  bbox:
  - -122.6799771
  - 45.5203911
  - -122.6790968
  - 45.5208509
  index_anchor_offset_m: 6.5
---

# 96001003 — Morgan Building

720 Washington St., SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `306bfebd-71cb-4b85-bbb6-3c74080fa4f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001003.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
