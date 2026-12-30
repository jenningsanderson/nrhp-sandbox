---
nrhp_ref: '11000077'
nrhp_refs_all:
- '11000077'
name: DeGuire, Murton E. and Lillian, House
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 631 B St
gers_id: 6bd3c341-8eba-46a7-a26c-c0bca9c3eae9
status: finished
publishable: true
held_reason: null
lon: -122.7793934
lat: 45.00985798
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000077
  review: pipeline/manual-review/11000077-REVIEW.md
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
source_script: pipeline/manual/11000077.py
model_file: models/oregon/marion/models-by-gers/6bd3c341-8eba-46a7-a26c-c0bca9c3eae9.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.7793934
  lat: 45.00985798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003f13060ae1b15ec07fcd830541814640e0dcbaf6e0b15ec0e2523afd458146402786e464e2b15ec006cdf80846814640511c9b78e2b15ec00e886b10418146403f13060ae1b15ec07fcd830541814640
  bbox:
  - -122.7794477
  - 45.0097968
  - -122.7793557
  - 45.0099498
  index_anchor_offset_m: 1.8
---

# 11000077 — DeGuire, Murton E. and Lillian, House

631 B St, Silverton, Marion County, Oregon.

Status **finished**. GERS `6bd3c341-8eba-46a7-a26c-c0bca9c3eae9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000077.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
