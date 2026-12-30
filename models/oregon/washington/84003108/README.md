---
nrhp_ref: '84003108'
nrhp_refs_all:
- '84003108'
name: Linklater, Zula, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 230 NE 2nd Ave.
gers_id: c69e01ca-9080-491c-b0b3-4da7151ac093
status: finished
publishable: true
held_reason: null
lon: -122.9875725
lat: 45.52440398181818
eave_height_m: 6.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003108
  review: pipeline/manual-review/84003108-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003108.py
model_file: models/oregon/washington/models-by-gers/c69e01ca-9080-491c-b0b3-4da7151ac093.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.9875725
  lat: 45.52440398181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000027f8a6e933bf5ec0545b45da21c34640672618ce35bf5ec0545b45da21c34640672618ce35bf5ec0d931642b1ec346402c561eee34bf5ec0d931642b1ec346402c561eee34bf5ec074e2bc491dc3464027f8a6e933bf5ec074e2bc491dc3464027f8a6e933bf5ec09d137b681fc34640093ebc9d33bf5ec09d137b681fc34640093ebc9d33bf5ec03143e38920c3464027f8a6e933bf5ec03143e38920c3464027f8a6e933bf5ec0545b45da21c34640
  bbox:
  - -122.987659
  - 45.5243313
  - -122.9875254
  - 45.5244706
  index_anchor_offset_m: 1.85
---

# 84003108 — Linklater, Zula, House

230 NE 2nd Ave., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `c69e01ca-9080-491c-b0b3-4da7151ac093`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003108.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
