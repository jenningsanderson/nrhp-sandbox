---
nrhp_ref: 05001149
nrhp_refs_all:
- 05001149
name: Palestine Lodge
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6401 S. E. Foster Rd.
gers_id: 165084d0-bb49-4162-89fa-7ae534315d45
status: finished
publishable: true
held_reason: null
lon: -122.59669455714285
lat: 45.49009894285714
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001149
  review: pipeline/manual-review/05001149-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05001149.py
model_file: models/oregon/multnomah/models-by-gers/165084d0-bb49-4162-89fa-7ae534315d45.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59669455714285
  lat: 45.49009894285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000007e84ab4d2da65ec04d3162fab9be4640c5611f532da65ec0ce870c50bfbe4640573ac4e432a65ec00f49884dbfbe464027b627ed32a65ec0d69ea39fbabe464087d569ee32a65ec077b00ffcb9be46405ee9c60531a65ec0c54d57c1b9be46407e84ab4d2da65ec04d3162fab9be4640
  bbox:
  - -122.5968586
  - 45.4900438
  - -122.5965151
  - 45.4902134
  index_anchor_offset_m: 4.77
---

# 05001149 — Palestine Lodge

6401 S. E. Foster Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `165084d0-bb49-4162-89fa-7ae534315d45`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001149.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
