---
nrhp_ref: '88000303'
nrhp_refs_all:
- '88000303'
name: Noonan--Norblad House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1625 Grand Ave.
gers_id: 9ee02aa3-bc59-4be3-b519-f1cb1d632e56
status: finished
publishable: true
held_reason: null
lon: -123.82506324
lat: 46.18595724
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000303
  review: pipeline/manual-review/88000303-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88000303.py
model_file: models/oregon/clatsop/models-by-gers/9ee02aa3-bc59-4be3-b519-f1cb1d632e56.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82506324
  lat: 46.18595724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000de1a7d71cef45ec05c8dec4acb1747405c14877dccf45ec056e4219dcb174740e53cadecccf45ec02add02aed017474031a30ee1cef45ec09bc6f65ad0174740de1a7d71cef45ec05c8dec4acb174740
  bbox:
  - -123.8251269
  - 46.1858915
  - -123.8249811
  - 46.1860559
  index_anchor_offset_m: 1.94
---

# 88000303 — Noonan--Norblad House

1625 Grand Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `9ee02aa3-bc59-4be3-b519-f1cb1d632e56`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000303.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
