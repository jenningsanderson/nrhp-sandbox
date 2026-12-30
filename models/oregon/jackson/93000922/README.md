---
nrhp_ref: '93000922'
nrhp_refs_all:
- '93000922'
name: Pelton, John and Charlotte, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 228 B St.
gers_id: 4e40b577-ccea-4368-a180-86207f5e1822
status: finished
publishable: true
held_reason: null
lon: -122.71137947777778
lat: 42.197589122222226
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000922
  review: pipeline/manual-review/93000922-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000922.py
model_file: models/oregon/jackson/models-by-gers/4e40b577-ccea-4368-a180-86207f5e1822.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71137947777778
  lat: 42.197589122222226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000850daa6887ad5ec0e53f49264c194540f6aee6a587ad5ec0c85ae8ef4a19454014aeec2788ad5ec0bc7e1c284b1945407f8f55a588ad5ec0767c6aab481945403e4adbae86ad5ec0e1a826d247194540d368723186ad5ec027abd84e4a194540861046a286ad5ec0e012807f4a194540156f096586ad5ec092b7b7b64b194540850daa6887ad5ec0e53f49264c194540
  bbox:
  - -122.7114652
  - 42.1975043
  - -122.7113155
  - 42.1976364
  index_anchor_offset_m: 3.86
---

# 93000922 — Pelton, John and Charlotte, House

228 B St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `4e40b577-ccea-4368-a180-86207f5e1822`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000922.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rental house not in footprint/model
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
