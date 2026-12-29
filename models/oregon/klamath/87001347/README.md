---
nrhp_ref: '87001347'
nrhp_refs_all:
- '87001347'
name: Crater Lake Superintendent's Residence
state: oregon
county: Klamath
county_slug: klamath
city: Crater Lake National Park
address: Munson Valley
gers_id: 49ec490e-630a-4ff4-81f8-d879b52b1dc2
status: finished
publishable: true
held_reason: null
lon: -122.137481
lat: 42.9002234
eave_height_m: 2.9
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001347
  review: pipeline/manual-review/87001347-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001347.py
model_file: models/oregon/klamath/models-by-gers/49ec490e-630a-4ff4-81f8-d879b52b1dc2.gltf
index: models/oregon/klamath/index.yaml
---

# 87001347 — Crater Lake Superintendent's Residence

Munson Valley, Crater Lake National Park, Klamath County, Oregon.

Status **finished**. GERS `49ec490e-630a-4ff4-81f8-d879b52b1dc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cross-plan footprint composed as centre+N/S wing volumes within envelope; boulder coursing not modelled
- Render1: chimney towered over roof and dormers buried - chimney slimmed/lowered, dormers enlarged

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)
