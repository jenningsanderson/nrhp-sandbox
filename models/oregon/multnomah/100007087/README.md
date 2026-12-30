---
nrhp_ref: '100007087'
nrhp_refs_all:
- '100007087'
name: O.K. Jeffery Aircraft Factory
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3300 NE Broadway
gers_id: 74769ac7-bd98-4978-a8a7-43f9d811b15c
status: finished
publishable: true
held_reason: null
lon: -122.63021282222222
lat: 45.534949788888895
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007087
  review: pipeline/manual-review/100007087-REVIEW.md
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
source_script: pipeline/manual/100007087.py
model_file: models/oregon/multnomah/models-by-gers/74769ac7-bd98-4978-a8a7-43f9d811b15c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63021282222222
  lat: 45.534949788888895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000004ecd8a4d50a85ec0ea5674907cc4464001987cfd5aa85ec0ea5674907cc4464001987cfd5aa85ec08eaed2dd75c4464020fc7a7459a85ec02959f38876c4464080f3e2c457a85ec0760aa82677c44640b785425f55a85ec0b7df90fc77c446402f1e392d53a85ec06fd16e9978c446404ecd8a4d50a85ec05d7aea4779c446404ecd8a4d50a85ec0ea5674907cc44640
  bbox:
  - -122.6305536
  - 45.534847
  - -122.6299013
  - 45.5350514
  index_anchor_offset_m: 4.67
---

# 100007087 — O.K. Jeffery Aircraft Factory

3300 NE Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `74769ac7-bd98-4978-a8a7-43f9d811b15c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
