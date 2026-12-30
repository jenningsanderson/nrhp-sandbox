---
nrhp_ref: '13000057'
nrhp_refs_all:
- '13000057'
name: Deedon, Ed and Genevieve, Homestead
state: oregon
county: Deschutes
county_slug: deschutes
city: La Pine
address: 15600 Deedon Rd.
gers_id: 110c467c-a120-4781-9b72-c5e0891eb155
status: finished
publishable: true
held_reason: null
lon: -121.53592631428572
lat: 43.718339300000004
eave_height_m: 3.0
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000057
  review: pipeline/manual-review/13000057-REVIEW.md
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
source_script: pipeline/manual/13000057.py
model_file: models/oregon/deschutes/models-by-gers/110c467c-a120-4781-9b72-c5e0891eb155.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.53592631428572
  lat: 43.718339300000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000008bac904d4d625ec0722e6a9cf2db454038dc476e4d625ec03d4ff2d9f0db4540c16966d24b625ec0a32e089bf0db4540aacb738e4b625ec0245dd83ff4db45402c62d8614c625ec0d08c8f60f4db454097d013854c625ec0ef7d607df2db45408bac904d4d625ec0722e6a9cf2db4540
  bbox:
  - -121.535976
  - 43.7182802
  - -121.5358616
  - 43.7183953
  index_anchor_offset_m: 2.55
---

# 13000057 — Deedon, Ed and Genevieve, Homestead

15600 Deedon Rd., La Pine, Deschutes County, Oregon.

Status **finished**. GERS `110c467c-a120-4781-9b72-c5e0891eb155`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000057.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
