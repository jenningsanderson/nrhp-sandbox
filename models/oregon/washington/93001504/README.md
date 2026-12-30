---
nrhp_ref: '93001504'
nrhp_refs_all:
- '93001504'
name: Ray, Harold Wass, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 5611 NE. Elam Young Pkwy.
gers_id: f048c828-b27c-4cf0-9da4-b60175a6c34c
status: finished
publishable: true
held_reason: null
lon: -122.92194033076923
lat: 45.53062440769231
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001504
  review: pipeline/manual-review/93001504-REVIEW.md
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
source_script: pipeline/manual/93001504.py
model_file: models/oregon/washington/models-by-gers/f048c828-b27c-4cf0-9da4-b60175a6c34c.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.92194033076923
  lat: 45.53062440769231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000024d6e25300bb5ec0fe2955a2ecc34640a686ec7200bb5ec0bc90b355eec346409ece15a504bb5ec015dcb4beedc34640b6e2d17c04bb5ec010f7a287ebc34640ec8502b603bb5ec040a951a3ebc34640da311a9e03bb5ec0054f2157eac34640231bfe8900bb5ec0c317dcc5eac346405371885d00bb5ec00cd01154e8c34640483fd0c0feba5ec02a73f38de8c346404268f3eefeba5ec040f10813ebc346401ed72bd1feba5ec028af3a17ebc3464036470cf1feba5ec0e010aad4ecc3464024d6e25300bb5ec0fe2955a2ecc34640
  bbox:
  - -122.9221585
  - 45.5305276
  - -122.9217989
  - 45.5307109
  index_anchor_offset_m: 1.11
---

# 93001504 — Ray, Harold Wass, House

5611 NE. Elam Young Pkwy., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `f048c828-b27c-4cf0-9da4-b60175a6c34c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001504.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
