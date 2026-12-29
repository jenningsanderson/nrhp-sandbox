---
nrhp_ref: '06000662'
nrhp_refs_all:
- '06000662'
name: Marx--Schaefers House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1718 Lincoln St.
gers_id: 3227ba9f-3b87-40a1-a92e-6604ac83ecc6
status: finished
publishable: true
held_reason: null
lon: -123.09737490238209
lat: 44.04090587426033
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000662
  review: pipeline/manual-review/06000662-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged-garage
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted
    by reviewer.'
sculpt: sculpt.py
source_script: pipeline/manual/06000662.py
model_file: models/oregon/lane/models-by-gers/3227ba9f-3b87-40a1-a92e-6604ac83ecc6.gltf
index: models/oregon/lane/index.yaml
---

# 06000662 — Marx--Schaefers House

1718 Lincoln St., Eugene, Lane County, Oregon.

Status **finished**. GERS `3227ba9f-3b87-40a1-a92e-6604ac83ecc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000662.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged-garage

## Gaps

- East strip not modelled; shared polygon split needed

## Judge / review summary

Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted by reviewer.
