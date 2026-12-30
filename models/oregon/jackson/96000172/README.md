---
nrhp_ref: '96000172'
nrhp_refs_all:
- '96000172'
name: Medford Central Firehall
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 110 E. Sixth St.
gers_id: 8ad64b3f-39c6-4cc5-8651-d1b766a93d41
status: finished
publishable: true
held_reason: null
lon: -122.87337504
lat: 42.327408059999996
eave_height_m: 8.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000172
  review: pipeline/manual-review/96000172-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2;
    footprint merges adjacent volume(s), rematch/split needed independentReviewNote: same-agent critical
    judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/96000172.py
model_file: models/oregon/jackson/models-by-gers/8ad64b3f-39c6-4cc5-8651-d1b766a93d41.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87337504
  lat: 42.327408059999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000440c8519e4b75ec046387705ec294540ac962a07e9b75ec0bf0af0dde62945408af4914ae7b75ec092da7a3ce3294540ebc9575de2b75ec018080264e8294540440c8519e4b75ec046387705ec294540
  bbox:
  - -122.8735979
  - 42.3272472
  - -122.8731912
  - 42.3275153
  index_anchor_offset_m: 3.37
---

# 96000172 — Medford Central Firehall

110 E. Sixth St., Medford, Jackson County, Oregon.

Status **finished**. GERS `8ad64b3f-39c6-4cc5-8651-d1b766a93d41`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000172.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Address renumbering assumptive
- Tower cap simplified

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2; footprint merges adjacent volume(s), rematch/split needed independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
