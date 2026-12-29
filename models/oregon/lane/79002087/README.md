---
nrhp_ref: '79002087'
nrhp_refs_all:
- '79002087'
name: Oregon Electric Railway Passenger Station
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 27 E. 5th St.
gers_id: 60701f1f-35ca-458b-bad1-4e372eb62723
status: finished
publishable: true
held_reason: null
lon: -123.0922352559201
lat: 44.05465558047262
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002087
  review: pipeline/manual-review/79002087-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint 56.4x32.9m vs station 140x36ft (42.7x11.0m)
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002087.py
model_file: models/oregon/lane/models-by-gers/60701f1f-35ca-458b-bad1-4e372eb62723.gltf
index: models/oregon/lane/index.yaml
---

# 79002087 — Oregon Electric Railway Passenger Station

27 E. 5th St., Eugene, Lane County, Oregon.

Status **finished**. GERS `60701f1f-35ca-458b-bad1-4e372eb62723`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 56.4x32.9m vs station 140x36ft (42.7x11.0m)

## Gaps

- North complex not modelled; shared polygon split needed

## Judge / review summary

Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview: recorded (separate agent)
