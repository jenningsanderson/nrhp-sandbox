---
nrhp_ref: '07001261'
nrhp_refs_all:
- '07001261'
name: Pearson Mortuary
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 301 NE Knott St.
gers_id: e870f667-9fbe-4f41-822a-970ec7e1b3b9
status: finished
publishable: true
held_reason: null
lon: -122.66296313076924
lat: 45.54212277692307
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001261
  review: pipeline/manual-review/07001261-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 609m2 merges single-story mortuary with detached
    contributing garage at NE corner into one mass; modelled on footprint, needs split/rematch | Verdict:
    Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3
    (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/07001261.py
model_file: models/oregon/multnomah/models-by-gers/e870f667-9fbe-4f41-822a-970ec7e1b3b9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66296313076924
  lat: 45.54212277692307
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000d000000b164332c6baa5ec05841672d60c5464034e72a276baa5ec07e607df266c54640cf914bd26baa5ec0132054f366c54640a5129ed06baa5ec0e24dc81869c54640c8e248b16daa5ec0a18c4c1b69c54640f261f6b26daa5ec066f09cd266c54640cdc75ae86faa5ec0baeef7d566c5464056664aeb6faa5ec0217e593563c546409cca582371aa5ec04afd063763c54640fce99a2471aa5ec0ec9ee17261c54640bb2e579a6faa5ec02d605d7061c5464050ee2d9b6faa5ec0fe3d1d3460c54640b164332c6baa5ec05841672d60c54640
  bbox:
  - -122.6631557
  - 45.5419976
  - -122.6627901
  - 45.5422701
  index_anchor_offset_m: 2.13
---

# 07001261 — Pearson Mortuary

301 NE Knott St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e870f667-9fbe-4f41-822a-970ec7e1b3b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001261.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Main/garage/addition lobes modelled at separate heights in one shared polygon
- Balustrade railing simplified

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 609m2 merges single-story mortuary with detached contributing garage at NE corner into one mass; modelled on footprint, needs split/rematch | Verdict: Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
