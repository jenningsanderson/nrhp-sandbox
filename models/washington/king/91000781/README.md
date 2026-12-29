---
nrhp_ref: '91000781'
nrhp_refs_all:
- '91000781'
name: Blomeen, Oscar, House
state: washington
county: King
county_slug: king
city: Auburn
address: 324 B St. NE.
gers_id: 4a72cd33-ee7d-4947-b861-5b59c9de6bae
status: finished
publishable: true
held_reason: null
lon: -122.2276132
lat: 47.3109251
eave_height_m: 5.7
total_height_m: 10.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000781
  review: pipeline/manual-review/91000781-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/91000781.py
model_file: models/washington/king/models-by-gers/4a72cd33-ee7d-4947-b861-5b59c9de6bae.gltf
index: models/washington/king/index.yaml
---

# 91000781 — Blomeen, Oscar, House

324 B St. NE., Auburn, King County, Washington.

Status **finished**. GERS `4a72cd33-ee7d-4947-b861-5b59c9de6bae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000781.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- House delineated inside footprint incl veranda/tower; garage/contributing + rear house not modelled
- Interior hospital rooms not modelled

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
