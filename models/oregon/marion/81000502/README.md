---
nrhp_ref: '81000502'
nrhp_refs_all:
- '81000502'
name: Bents, Frederick, House
state: oregon
county: Marion
county_slug: marion
city: Aurora
address: 22776 Bents Rd., NE
gers_id: 784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29
status: finished
publishable: true
held_reason: null
lon: -122.8085384
lat: 45.2502202
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000502
  review: pipeline/manual-review/81000502-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000502.py
model_file: models/oregon/marion/models-by-gers/784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29.gltf
index: models/oregon/marion/index.yaml
---

# 81000502 — Bents, Frederick, House

22776 Bents Rd., NE, Aurora, Marion County, Oregon.

Status **finished**. GERS `784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000502.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
