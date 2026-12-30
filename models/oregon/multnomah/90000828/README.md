---
nrhp_ref: '90000828'
nrhp_refs_all:
- '90000828'
name: Rosenberg, Dr. J. J., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1792 SW. Montgomery Dr.
gers_id: 9e9a654b-3126-4381-afa6-03f8ad9f3021
status: finished
publishable: true
held_reason: null
lon: -122.69731298947367
lat: 45.51560581052632
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000828
  review: pipeline/manual-review/90000828-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000828.py
model_file: models/oregon/multnomah/models-by-gers/9e9a654b-3126-4381-afa6-03f8ad9f3021.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69731298947367
  lat: 45.51560581052632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000e4350aa49fac5ec0be9aa84a00c24640ded4f6659fac5ec05e8c37e801c24640dd860783a1ac5ec04630c4a002c246409b0aa7bba1ac5ec017b25f1c01c2464072e71d02a2ac5ec065abcb2901c2464042a89c40a2ac5ec0362d67a5ffc146408fcf1a72a2ac5ec024a8d02f00c246402a4c29f9a2ac5ec03795fbd3fcc1464013cb773aa1ac5ec0799e2e41fcc146407edd8e15a1ac5ec07fb78a0ffdc14640600c9bb7a0ac5ec0eac9a1eafcc14640d223a188a0ac5ec0bab59613fec14640192f27b2a0ac5ec001aa132bfec14640c0e6c182a0ac5ec0c55d1844ffc14640f09b0cd89fac5ec0adbf2500ffc14640ea23f0879fac5ec02a99524dffc14640970e8c729fac5ec065df15c1ffc14640d2e1218c9fac5ec077a62b3300c24640e4350aa49fac5ec0be9aa84a00c24640
  bbox:
  - -122.6974471
  - 45.5155107
  - -122.6972289
  - 45.5157052
  index_anchor_offset_m: 1.25
---

# 90000828 — Rosenberg, Dr. J. J., House

1792 SW. Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9e9a654b-3126-4381-afa6-03f8ad9f3021`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
