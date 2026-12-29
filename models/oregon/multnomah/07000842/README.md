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
lon: -122.6858986474962
lat: 45.50440738585578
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
