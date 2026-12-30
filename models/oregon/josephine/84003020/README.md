---
nrhp_ref: '84003020'
nrhp_refs_all:
- '84003020'
name: McLean, Robert and Lucy, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 724 NW 4th St.
gers_id: 78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18
status: finished
publishable: true
held_reason: null
lon: -123.32673844000001
lat: 42.44536496
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003020
  review: pipeline/manual-review/84003020-REVIEW.md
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
source_script: pipeline/manual/84003020.py
model_file: models/oregon/josephine/models-by-gers/78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32673844000001
  lat: 42.44536496
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c91ccbbbead45ec0ca14185701394540601624c7e7d45ec09b68a1aeff38454030ac2c1be7d45ec0cf5b8649023945409ab2d30fead45ec0fe07fdf103394540c91ccbbbead45ec0ca14185701394540
  bbox:
  - -123.326827
  - 42.4453028
  - -123.3266056
  - 42.4454329
  index_anchor_offset_m: 1.85
---

# 84003020 — McLean, Robert and Lucy, House

724 NW 4th St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003020.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
