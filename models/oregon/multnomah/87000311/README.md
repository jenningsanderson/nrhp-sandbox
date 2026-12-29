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
lon: -122.7003231
lat: 45.5287836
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
