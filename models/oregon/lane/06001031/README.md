---
nrhp_ref: '06001031'
nrhp_refs_all:
- '06001031'
name: Rice Apartments
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 360 W. 13th Ave.
gers_id: d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d
status: finished
publishable: true
held_reason: null
lon: -123.0978864
lat: 44.0453096
eave_height_m: 6.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001031
  review: pipeline/manual-review/06001031-REVIEW.md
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
source_script: pipeline/manual/06001031.py
model_file: models/oregon/lane/models-by-gers/d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0978864
  lat: 44.0453096
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cba0dae044c65ec051f9d7f2ca0546400ef8fc3042c65ec0e085add9ca0546408542041c42c65ec060c8ea56cf05464042ebe1cb44c65ec0d13b1570cf054640cba0dae044c65ec051f9d7f2ca054640
  bbox:
  - -123.097954
  - 44.045253
  - -123.097785
  - 44.045393
  index_anchor_offset_m: 2.01
---

# 06001031 — Rice Apartments

360 W. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001031.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
