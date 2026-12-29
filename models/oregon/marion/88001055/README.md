---
nrhp_ref: '88001055'
nrhp_refs_all:
- '88001055'
name: Oregon State Capitol
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 255 Capitol St. NE
gers_id: 4f9c4514-f938-4213-b1a6-007c1beb4ec5
status: finished
publishable: true
held_reason: null
lon: -123.0287534
lat: 44.9392867
eave_height_m: 16
total_height_m: 51
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001055
  review: pipeline/manual-review/88001055-REVIEW.md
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
source_script: pipeline/manual/88001055.py
model_file: models/oregon/marion/models-by-gers/4f9c4514-f938-4213-b1a6-007c1beb4ec5.gltf
index: models/oregon/marion/index.yaml
---

# 88001055 — Oregon State Capitol

255 Capitol St. NE, Salem, Marion County, Oregon.

Status **finished**. GERS `4f9c4514-f938-4213-b1a6-007c1beb4ec5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001055.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
