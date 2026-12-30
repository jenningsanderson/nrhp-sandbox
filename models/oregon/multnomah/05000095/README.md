---
nrhp_ref: 05000095
nrhp_refs_all:
- 05000095
name: McDougall--Campbell House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3846 N.W. Thurman St.
gers_id: 401d16be-0d7e-45b1-b058-b359a2b17be8
status: finished
publishable: true
held_reason: null
lon: -122.72215432222222
lat: 45.53959496666667
eave_height_m: 6.3
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000095
  review: pipeline/manual-review/05000095-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000095.py
model_file: models/oregon/multnomah/models-by-gers/401d16be-0d7e-45b1-b058-b359a2b17be8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.72215432222222
  lat: 45.53959496666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e444605136ae5ec0d4015a0410c54640d8b04bf935ae5ec07349d57613c546406648ba0b39ae5ec055ba601514c54640e30ade4639ae5ec062122ee411c5464072b1587938ae5ec015ebafb211c5464019c5179238ae5ec0331e00cc10c546405ace4aff37ae5ec0982b28b110c54640438c7c0338ae5ec09ed4f25e10c54640e444605136ae5ec0d4015a0410c54640
  bbox:
  - -122.7222459
  - 45.5395513
  - -122.7220443
  - 45.5396754
  index_anchor_offset_m: 4.21
---

# 05000095 — McDougall--Campbell House

3846 N.W. Thurman St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `401d16be-0d7e-45b1-b058-b359a2b17be8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000095.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
