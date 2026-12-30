---
nrhp_ref: '81000479'
nrhp_refs_all:
- '81000479'
name: Jackson, C. S. "Sam", Log House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 14999 S. Springwater Rd.
gers_id: 93ab535e-3cda-4e1d-92ac-e8644a178e85
status: finished
publishable: true
held_reason: null
lon: -122.49404583636364
lat: 45.38863484545455
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000479
  review: pipeline/manual-review/81000479-REVIEW.md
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
source_script: pipeline/manual/81000479.py
model_file: models/oregon/clackamas/models-by-gers/93ab535e-3cda-4e1d-92ac-e8644a178e85.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.49404583636364
  lat: 45.38863484545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000988a8d799d9f5ec08c362273c0b14640d3461a819d9f5ec0cd0b0b49c1b14640a848cf3ea09f5ec03e23111ac1b14640ccab8438a09f5ec04442a55bc0b146404fa1a98da09f5ec03205c655c0b146404f5c8e57a09f5ec0d0e16b19bab146409e8f7c6f9d9f5ec01e09ea4abab1464050c422869d9f5ec093bd4ae3bcb14640d3a5da029d9f5ec06439aeebbcb146408cf678219d9f5ec09e730179c0b14640988a8d799d9f5ec08c362273c0b14640
  bbox:
  - -122.4941744
  - 45.3884918
  - -122.4939582
  - 45.3887111
  index_anchor_offset_m: 1.69
---

# 81000479 — Jackson, C. S. "Sam", Log House

14999 S. Springwater Rd., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `93ab535e-3cda-4e1d-92ac-e8644a178e85`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000479.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
