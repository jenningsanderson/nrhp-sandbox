---
nrhp_ref: 09000707
nrhp_refs_all:
- 09000707
name: Memorial Coliseum
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1401 N. Wheeler Ave./ 300 N. Winning St.
gers_id: 91d98b4d-63fe-49a7-823d-8de9a83836cd
status: finished
publishable: true
held_reason: null
lon: -122.66917596428571
lat: 45.53194238571429
eave_height_m: 24.5
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000707
  review: pipeline/manual-review/09000707-REVIEW.md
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
source_script: pipeline/manual/09000707.py
model_file: models/oregon/multnomah/models-by-gers/91d98b4d-63fe-49a7-823d-8de9a83836cd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66917596428571
  lat: 45.53194238571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e00000035571701dfaa5ec0a96e89b729c44640a7dc8ebae7aa5ec037be9b1320c446404f690e5ad9aa5ec0097c348b06c4464034c1cb67d4aa5ec0cac16c020cc4464059a08268d2aa5ec0ba06c77608c4464049ced3caceaa5ec0060830760cc44640fbce2f4ad0aa5ec087f4801e0fc446405479f134cfaa5ec051db865110c446400eb9beb4cdaa5ec011b0b1a60dc4464045ad7a0acaaa5ec0aaaa86b311c446404a4d710bccaa5ec0a2235e4315c44640940e7b46c7aa5ec0818241881ac446408d62b9a5d5aa5ec08645fb0e34c4464035571701dfaa5ec0a96e89b729c44640
  bbox:
  - -122.6703936
  - 45.5314497
  - -122.6684128
  - 45.5328387
  index_anchor_offset_m: 28.5
---

# 09000707 — Memorial Coliseum

1401 N. Wheeler Ave./ 300 N. Winning St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `91d98b4d-63fe-49a7-823d-8de9a83836cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000707.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
