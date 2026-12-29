---
nrhp_ref: 00000802
nrhp_refs_all:
- 00000802
name: Eden Valley Orchard
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 2488 Voorhies Rd,
gers_id: 6c41f1b7-35a3-46f5-a2d6-d0b85c079457
status: finished
publishable: true
held_reason: null
lon: -122.8468007
lat: 42.2872766
eave_height_m: 7
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000802
  review: pipeline/manual-review/00000802-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/00000802.py
model_file: models/oregon/jackson/models-by-gers/6c41f1b7-35a3-46f5-a2d6-d0b85c079457.gltf
index: models/oregon/jackson/index.yaml
---

# 00000802 — Eden Valley Orchard

2488 Voorhies Rd,, Medford, Jackson County, Oregon.

Status **finished**. GERS `6c41f1b7-35a3-46f5-a2d6-d0b85c079457`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000802.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
