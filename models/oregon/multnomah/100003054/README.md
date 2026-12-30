---
nrhp_ref: '100003054'
nrhp_refs_all:
- '100003054'
name: Goldsmith, Bernard and Emma, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1507 NW 24th Ave.
gers_id: 175b3c63-fbd0-4408-a8f9-e5568bab9fae
status: finished
publishable: true
held_reason: null
lon: -122.70113213529412
lat: 45.53348353529412
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003054
  review: pipeline/manual-review/100003054-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: wall colour to grey in embedded exterior photos, shingle-clad
    upper band added, porch/gablet retained, azimuth to east front'
sculpt: sculpt.py
source_script: pipeline/manual/100003054.py
model_file: models/oregon/multnomah/models-by-gers/175b3c63-fbd0-4408-a8f9-e5568bab9fae.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70113213529412
  lat: 45.53348353529412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000009fd9bffcdfac5ec027abd84e4ac44640349996fddfac5ec027d9ea724ac44640c8242367e1ac5ec04520a8644ac4464051ac0958e1ac5ec017a87b5347c446406fb1474de0ac5ec011a38c5d47c446405e746847e0ac5ec0295b24ed46c446409a67db1fdeac5ec03b9803f346c44640a688c21ddeac5ec035ef384547c446407d68d59dddac5ec0a02f624447c44640a0e293a9ddac5ec05d6276604ac4464005d61643deac5ec0c29db0694ac446403b76ab42deac5ec0512a86504ac44640c328081edfac5ec0fe2b2b4d4ac446407c4b9418dfac5ec08757edf549c44640c3e050aedfac5ec0f29716f549c446400bbec4b3dfac5ec0e6e95c514ac446409fd9bffcdfac5ec027abd84e4ac44640
  bbox:
  - -122.7012575
  - 45.5334145
  - -122.7010264
  - 45.533522
  index_anchor_offset_m: 1.92
---

# 100003054 — Goldsmith, Bernard and Emma, House

1507 NW 24th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `175b3c63-fbd0-4408-a8f9-e5568bab9fae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003054.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: wall colour to grey in embedded exterior photos, shingle-clad upper band added, porch/gablet retained, azimuth to east front
