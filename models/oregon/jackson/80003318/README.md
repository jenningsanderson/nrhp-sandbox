---
nrhp_ref: '80003318'
nrhp_refs_all:
- '80003318'
name: Eddings-Provost House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 364 Vista St.
gers_id: 0a9db3f9-dae5-43cb-840f-34bbc4d85732
status: finished
publishable: true
held_reason: null
lon: -122.71112463846154
lat: 42.19297146153846
eave_height_m: 6.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003318
  review: pipeline/manual-review/80003318-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/80003318.py
model_file: models/oregon/jackson/models-by-gers/0a9db3f9-dae5-43cb-840f-34bbc4d85732.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71112463846154
  lat: 42.19297146153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000d0000007c2c7de882ad5ec07cbaba63b118454035272f3281ad5ec034f44f70b118454047640e3881ad5ec069d3c732b31845408e27ddf181ad5ec05796e82cb31845408822eefb81ad5ec03eec8502b6184540e621533e84ad5ec00835e8f0b5184540fe63213a84ad5ec0a98e0bbdb418454057f1a19f84ad5ec05690b0b9b41845407b54579984ad5ec0b6700ff8b218454010bba58b83ad5ec0f22c9cffb21845401cdc8c8983ad5ec0a57be761b2184540998a43ec82ad5ec08d391966b21845407c2c7de882ad5ec07cbaba63b1184540
  bbox:
  - -122.7112197
  - 42.1929135
  - -122.7110105
  - 42.1930545
  index_anchor_offset_m: 1.86
---

# 80003318 — Eddings-Provost House

364 Vista St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `0a9db3f9-dae5-43cb-840f-34bbc4d85732`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003318.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Polygon oversize merges veranda/rear mass

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
