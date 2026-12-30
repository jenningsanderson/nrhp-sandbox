---
nrhp_ref: '87000311'
nrhp_refs_all:
- '87000311'
name: Portland Fire Station No. 17
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 824 N.W. Twenty-fourth Ave.
gers_id: 19563f84-eb7f-4e60-905d-a3a9a985b086
status: finished
publishable: true
held_reason: null
lon: -122.70024492222223
lat: 45.52875392222222
eave_height_m: 8.35
total_height_m: 10.36
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000311
  review: pipeline/manual-review/87000311-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/87000311.py`,
    renders render1/render2/render3. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000311.py
model_file: models/oregon/multnomah/models-by-gers/19563f84-eb7f-4e60-905d-a3a9a985b086.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70024492222223
  lat: 45.52875392222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000077de9edcfac5ec04e147c2eaec3464036188ff7cfac5ec05e036c51b0c346400a140c42d4ac5ec03556ac2bb0c34640939bf232d4ac5ec04e48c6c5acc346402ae09ee7cfac5ec078f585ebacc34640b37e8eeacfac5ec00163c790adc3464019479b99cfac5ec0bfa14b93adc34640a2e58a9ccfac5ec00c530031aec34640077de9edcfac5ec04e147c2eaec34640
  bbox:
  - -122.7004552
  - 45.5287101
  - -122.7001709
  - 45.5288183
  index_anchor_offset_m: 6.92
---

# 87000311 — Portland Fire Station No. 17

824 N.W. Twenty-fourth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `19563f84-eb7f-4e60-905d-a3a9a985b086`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Engine doors modelled glazed-panel historic form (photos) though roll-up replacements existed at nomination; text says owner intended restoring swing doors
- Overture heightM 9.0 vs text 34ft/10.36m peak - text adopted for stepped parapet peak

## Judge / review summary

Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/87000311.py`, renders render1/render2/render3. independentReview: recorded (separate agent)
