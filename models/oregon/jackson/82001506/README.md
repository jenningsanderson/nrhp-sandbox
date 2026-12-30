---
nrhp_ref: '82001506'
nrhp_refs_all:
- '82001506'
name: Nininger, Amos and Vera, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 80 Hargadine St.
gers_id: d22edcda-a2e0-49b5-b1ed-529476b79e7c
status: finished
publishable: true
held_reason: null
lon: -122.71480614
lat: 42.1954222
eave_height_m: 4.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001506
  review: pipeline/manual-review/82001506-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge
    second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/82001506.py
model_file: models/oregon/jackson/models-by-gers/d22edcda-a2e0-49b5-b1ed-529476b79e7c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71480614
  lat: 42.1954222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000006907b710bfad5ec065abcb290119454028d6a9f2bdad5ec0d396845506194540b0e18edcbfad5ec0dfe2e13d07194540f1129cfac0ad5ec070f72812021945406907b710bfad5ec065abcb2901194540
  bbox:
  - -122.7149035
  - 42.195348
  - -122.7147185
  - 42.1955335
  index_anchor_offset_m: 2.09
---

# 82001506 — Nininger, Amos and Vera, House

80 Hargadine St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `d22edcda-a2e0-49b5-b1ed-529476b79e7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001506.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Oversize merges outbuilding/yard mass, assumptive

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
