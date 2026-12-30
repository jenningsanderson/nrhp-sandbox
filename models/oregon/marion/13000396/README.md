---
nrhp_ref: '13000396'
nrhp_refs_all:
- '13000396'
name: Moser, Joseph Henry, Barn
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 507 S. 3rd St.
gers_id: 17111cc5-19dd-4314-8e9f-cc2a55ec52f1
status: finished
publishable: true
held_reason: null
lon: -122.77734436
lat: 45.00339158
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000396.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000396.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000396
  review: pipeline/manual-review/13000396-REVIEW.md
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
source_script: pipeline/manual/13000396.py
model_file: models/oregon/marion/models-by-gers/17111cc5-19dd-4314-8e9f-cc2a55ec52f1.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.77734436
  lat: 45.00339158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002c595f6ec1b15ec0c1c018366f804640507a956bc0b15ec0fe6e70d86c80464028bfa0e0bdb15ec0095971056f804640cefdd5e3beb15ec0ccaa1963718046402c595f6ec1b15ec0c1c018366f804640
  bbox:
  - -122.7774311
  - 45.0033217
  - -122.7772142
  - 45.0034603
  index_anchor_offset_m: 1.71
---

# 13000396 — Moser, Joseph Henry, Barn

507 S. 3rd St., Silverton, Marion County, Oregon.

Status **finished**. GERS `17111cc5-19dd-4314-8e9f-cc2a55ec52f1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000396.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
