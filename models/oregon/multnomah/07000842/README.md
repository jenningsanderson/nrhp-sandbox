---
nrhp_ref: 07000842
nrhp_refs_all:
- 07000842
name: Costanzo Family House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 811 SW Broadway Dr.
gers_id: 6bc212f2-e10b-46c6-8999-618f1735a1f5
status: finished
publishable: true
held_reason: null
lon: -122.68589803333333
lat: 45.504412216666665
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000842
  review: pipeline/manual-review/07000842-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — HELD footprint 157m2 vs 34x28ft house (89m2) merges
    hillside double garage/terrace; needs rematch/split | Verdict: held independentReviewNote: same-agent
    critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/07000842.py
model_file: models/oregon/multnomah/models-by-gers/6bc212f2-e10b-46c6-8999-618f1735a1f5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68589803333333
  lat: 45.504412216666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000012000000fc146cc8e4ab5ec0bc46263b91c046406db30ccce5ab5ec08bea63f492c046407ff0ebd1e5ab5ec05b66c7fc92c04640c080b971e6ab5ec0e507533992c04640ae71ec8fe6ab5ec0d92b877192c0464030085163e7ab5ec05062218491c0464030da3e3fe7ab5ec08cc2894391c0464012d89c83e7ab5ec0d42cd0ee90c04640b45fd273e6ab5ec06391cb248fc0464031f4e38ae6ab5ec0f21da10b8fc04640790206eee5ab5ec03aa28c028ec0464049394ec0e5ab5ec0b148b8358ec046405b311290e5ab5ec0e17030e58dc046401a76ce05e4ab5ec0228898b78fc04640d3dd7536e4ab5ec0c2db831090c04640ebf1310ee4ab5ec069064c3b90c046407f805ab1e4ab5ec02dba505491c04640fc146cc8e4ab5ec0bc46263b91c04640
  bbox:
  - -122.6860055
  - 45.5043303
  - -122.6857924
  - 45.5044857
  index_anchor_offset_m: 0.54
---

# 07000842 — Costanzo Family House

811 SW Broadway Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6bc212f2-e10b-46c6-8999-618f1735a1f5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000842.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- House lobe + NE hillside garage delineated in articulated polygon
- Two-tier porch simplified

## Judge / review summary

Review verdicts: Verdict: HELD — HELD footprint 157m2 vs 34x28ft house (89m2) merges hillside double garage/terrace; needs rematch/split | Verdict: held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
