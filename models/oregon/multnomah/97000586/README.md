---
nrhp_ref: '97000586'
nrhp_refs_all:
- '97000586'
name: Annand--Loomis House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825 SW. Vista Ave.
gers_id: f7fde955-1856-4b87-95ad-5821b9e0478c
status: finished
publishable: true
held_reason: null
lon: -122.6970113
lat: 45.5144714
eave_height_m: 7.3
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000586
  review: pipeline/manual-review/97000586-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000586.py
model_file: models/oregon/multnomah/models-by-gers/f7fde955-1856-4b87-95ad-5821b9e0478c.gltf
index: models/oregon/multnomah/index.yaml
---

# 97000586 — Annand--Loomis House

1825 SW. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f7fde955-1856-4b87-95ad-5821b9e0478c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000586.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 6.1 below 2.5-story photo massing: eave 7.3/ridge 10.1 estimated from text+photo; verandah/portico extend beyond footprint edge; dormer arch simplified
- Render1->2 + independent-review render3 recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)
