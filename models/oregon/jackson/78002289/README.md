---
nrhp_ref: '78002289'
nrhp_refs_all:
- '78002289'
name: Lithia Springs Hotel
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 212 E. Main St.
gers_id: b7588293-5a54-4368-9dcb-e809161f7730
status: finished
publishable: true
held_reason: null
lon: -122.7128903
lat: 42.1957745
eave_height_m: 12.3
total_height_m: 29.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002289
  review: pipeline/manual-review/78002289-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: PUBLISHABLE. | Verdict: PUBLISHABLE. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002289.py
model_file: models/oregon/jackson/models-by-gers/b7588293-5a54-4368-9dcb-e809161f7730.gltf
index: models/oregon/jackson/index.yaml
---

# 78002289 — Lithia Springs Hotel

212 E. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `b7588293-5a54-4368-9dcb-e809161f7730`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002289.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 9.27 rejected (9 stories); total 29.65m from text floor heights+parapet/crown
- Footprint includes SE ballroom extension, modelled at wing height (labelled); tower placed at SE end of Main edge per 50ft tower+70ft wing=120ft face
- Fire escape omitted (later addition, photo-era); eagles abstracted as accent blocks

## Judge / review summary

Review verdicts: Verdict: PUBLISHABLE. | Verdict: PUBLISHABLE. independentReview: recorded (separate agent)
