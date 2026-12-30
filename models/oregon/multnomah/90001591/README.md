---
nrhp_ref: '90001591'
nrhp_refs_all:
- '90001591'
name: Wheeldon Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 910 SW. Park Ave.
gers_id: 912368dd-9542-440d-9e4a-6b4305f14e51
status: finished
publishable: true
held_reason: null
lon: -122.68128182857143
lat: 45.517973142857144
eave_height_m: 15.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001591
  review: pipeline/manual-review/90001591-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001591.py
model_file: models/oregon/multnomah/models-by-gers/912368dd-9542-440d-9e4a-6b4305f14e51.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68128182857143
  lat: 45.517973142857144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f83f76cd9aab5ec0c29db0694ac246408e05854199ab5ec0d4c6229749c24640006b7af596ab5ec0778b1b1252c2464028deb7109aab5ec01178bbb953c246407aa52c439cab5ec08c84b69c4bc24640bd6ce0b39aab5ec0752e7bc84ac24640f83f76cd9aab5ec0c29db0694ac24640
  bbox:
  - -122.6814125
  - 45.5178708
  - -122.6810888
  - 45.5181801
  index_anchor_offset_m: 6.85
---

# 90001591 — Wheeldon Apartment Building

910 SW. Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `912368dd-9542-440d-9e4a-6b4305f14e51`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001591.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
