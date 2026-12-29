---
nrhp_ref: '97000128'
nrhp_refs_all:
- '97000128'
name: Olympic Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 707 N.W. 19th St.
gers_id: cf7ba33c-19fd-4df8-9d6c-1acae56eaf44
status: finished
publishable: true
held_reason: null
lon: -122.6908402
lat: 45.5280107
eave_height_m: 10.8
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000128
  review: pipeline/manual-review/97000128-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000128.py
model_file: models/oregon/multnomah/models-by-gers/cf7ba33c-19fd-4df8-9d6c-1acae56eaf44.gltf
index: models/oregon/multnomah/index.yaml
---

# 97000128 — Olympic Apartment Building

707 N.W. 19th St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cf7ba33c-19fd-4df8-9d6c-1acae56eaf44`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000128.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
