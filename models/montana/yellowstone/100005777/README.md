---
nrhp_ref: '100005777'
nrhp_refs_all:
- '100005777'
name: Fratt-Link House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 142 Clark Ave.
gers_id: bb4ea6d7-5171-4c0b-ace5-2778a5544f66
status: finished
publishable: true
held_reason: null
lon: -108.52009114285714
lat: 45.77984985714286
eave_height_m: 5.31
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005777
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Moderate: Overture/OSM polygon is L-shaped with SW notch and only 10.2m south edge,
    inconsistent with flush bay+porch south front in photos; model regularizes main block (13.0x14.4m
    + porch/bay) within footprint bbox, SW notch not reproduced.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005777.py
model_file: models/montana/yellowstone/models-by-gers/bb4ea6d7-5171-4c0b-ace5-2778a5544f66.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.52009114285714
  lat: 45.77984985714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000016889e9449215bc0c5591135d1e34640fe45d09849215bc05ad76839d0e346402f185c7347215bc0b9dfa128d0e346408e20956247215bc022c66b5ed5e34640166ef9484a215bc0c2bd326fd5e34640cea78e554a215bc095d5743dd1e3464016889e9449215bc0c5591135d1e34640
  bbox:
  - -108.520162
  - 45.77979
  - -108.519982
  - 45.779951
  index_anchor_offset_m: 4.26
---

# 100005777 — Fratt-Link House

142 Clark Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `bb4ea6d7-5171-4c0b-ace5-2778a5544f66`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005777.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Queen Anne “Free Classic” style home in 1899
- Narrow horizontal siding and shingles in various patterns, red brick chimneys, an oculus window over the entry, and a witch’s cap turret
- workers split it into two sections and successfully moved it to its present Westside location

## Footprint mismatch

Moderate: Overture/OSM polygon is L-shaped with SW notch and only 10.2m south edge, inconsistent with flush bay+porch south front in photos; model regularizes main block (13.0x14.4m + porch/bay) within footprint bbox, SW notch not reproduced.

## Gaps

- NPS Text and Photos PDFs not digitized (1965-byte PNG placeholder returned for both); sculpted from Historic Montana sign text + front/corner photos instead, labeled
- Heights by photo proportion; Overture ML 5.31m eave/8.04m total rejected as too low for 2.5 stories
- North/west elevations unseen; window rhythm inferred
- Turret exact plan position (NE/east end) inferred from corner photo; shingle-pattern siding not differentiated from clapboard
- Chimneys rendered dark accent, not red brick (material palette limit)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
