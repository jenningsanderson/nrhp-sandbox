---
nrhp_ref: '89000084'
nrhp_refs_all:
- '89000084'
name: Krouse, Nettie, Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2106--12 SE Main
gers_id: 7f050316-3c3a-450f-801c-f079ca0af7ed
status: finished
publishable: true
held_reason: null
lon: -122.64424494999999
lat: 45.5134028
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000084
  review: pipeline/manual-review/89000084-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge
    render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/89000084.py
model_file: models/oregon/multnomah/models-by-gers/7f050316-3c3a-450f-801c-f079ca0af7ed.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000084 — Krouse, Nettie, Fourplex

2106--12 SE Main, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7f050316-3c3a-450f-801c-f079ca0af7ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000084.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- U courtyard void modelled inside outer rectangle; leg widths inferred
- East garage not in polygon, omitted

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
