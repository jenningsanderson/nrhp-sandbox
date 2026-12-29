---
nrhp_ref: '90001602'
nrhp_refs_all:
- '90001602'
name: Wilson, Woodrow, Junior High School
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 650 W. Twelfth Ave.
gers_id: 32ce56fd-bc6d-41af-87a8-73d822a46a15
status: finished
publishable: true
held_reason: null
lon: -123.1026398
lat: 44.0462339
eave_height_m: 9
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001602
  review: pipeline/manual-review/90001602-REVIEW.md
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
source_script: pipeline/manual/90001602.py
model_file: models/oregon/lane/models-by-gers/32ce56fd-bc6d-41af-87a8-73d822a46a15.gltf
index: models/oregon/lane/index.yaml
---

# 90001602 — Wilson, Woodrow, Junior High School

650 W. Twelfth Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `32ce56fd-bc6d-41af-87a8-73d822a46a15`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001602.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
