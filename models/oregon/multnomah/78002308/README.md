---
nrhp_ref: '78002308'
nrhp_refs_all:
- '78002308'
name: Beth Israel School
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1230 SW Main St.
gers_id: 0bbc0403-34a0-4711-a695-c293edb5cdd5
status: finished
publishable: true
held_reason: null
lon: -122.68641192222223
lat: 45.517875
eave_height_m: 12.8
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002308
  review: pipeline/manual-review/78002308-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: gabled facade projections multiplied/rescaled to photo,
    total corrected, azimuth to west front'
sculpt: sculpt.py
source_script: pipeline/manual/78002308.py
model_file: models/oregon/multnomah/models-by-gers/0bbc0403-34a0-4711-a695-c293edb5cdd5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68641192222223
  lat: 45.517875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000da925511eeab5ec035796fb147c24640daacfa5cedab5ec0ed28ce5147c24640876c205decab5ec0279133034bc24640ce18e604edab5ec0c8e41e5c4bc24640abe6de68ecab5ec00886bd9a4dc246403ef669cbefab5ec0cb1f1d684fc24640de8838e7f1ab5ec0d542249e47c2464003b34291eeab5ec04d6551d845c24640da925511eeab5ec035796fb147c24640
  bbox:
  - -122.6866396
  - 45.5177565
  - -122.6863015
  - 45.5180483
  index_anchor_offset_m: 4.69
---

# 78002308 — Beth Israel School

1230 SW Main St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0bbc0403-34a0-4711-a695-c293edb5cdd5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002308.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: gabled facade projections multiplied/rescaled to photo, total corrected, azimuth to west front
