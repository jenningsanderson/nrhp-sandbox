---
nrhp_ref: '87000698'
nrhp_refs_all:
- '87000698'
name: Ballou & Wright Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 327 N.W. Tenth Ave.
gers_id: b2246c17-c762-473b-8c58-dc56393cb4fe
status: finished
publishable: true
held_reason: null
lon: -122.6815273
lat: 45.5256582
eave_height_m: 20
total_height_m: 27
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000698
  review: pipeline/manual-review/87000698-REVIEW.md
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
source_script: pipeline/manual/87000698.py
model_file: models/oregon/multnomah/models-by-gers/b2246c17-c762-473b-8c58-dc56393cb4fe.gltf
index: models/oregon/multnomah/index.yaml
---

# 87000698 — Ballou & Wright Company Building

327 N.W. Tenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b2246c17-c762-473b-8c58-dc56393cb4fe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000698.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
