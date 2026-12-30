---
nrhp_ref: '97000142'
nrhp_refs_all:
- '97000142'
name: Whittle Garage Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 101 Oak St.
gers_id: e1ddb935-180d-4781-88fc-41e59bb681d4
status: finished
publishable: true
held_reason: null
lon: -122.71466505555554
lat: 42.19767621111111
eave_height_m: 4.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000142
  review: pipeline/manual-review/97000142-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000142.py
model_file: models/oregon/jackson/models-by-gers/e1ddb935-180d-4781-88fc-41e59bb681d4.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71466505555554
  lat: 42.19767621111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000009000000b676ecb1bead5ec072d41bff4f1945401b98816fbfad5ec036a2c5635019454033da4f6bbfad5ec0a97d84ab4d194540bc61365cbfad5ec0c7dee6e84c194540b15d90e3bdad5ec0a955aafa4b194540242b1ac6b8ad5ec0167431bc4819454054b252f7b7ad5ec00f07ae974b19454088b9a46abbad5ec0d22a44d14d194540b676ecb1bead5ec072d41bff4f194540
  bbox:
  - -122.7148093
  - 42.1975322
  - -122.7143534
  - 42.1977658
  index_anchor_offset_m: 6.57
---

# 97000142 — Whittle Garage Building

101 Oak St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `e1ddb935-180d-4781-88fc-41e59bb681d4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000142.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
