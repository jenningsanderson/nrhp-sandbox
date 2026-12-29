---
nrhp_ref: '73001582'
nrhp_refs_all:
- '73001582'
name: Pioneer Courthouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 520 SW Morrison St.
gers_id: 582abab3-97fb-49f1-a775-2aa8e738cfc3
status: finished
publishable: true
held_reason: null
lon: -122.6783966
lat: 45.5185852
eave_height_m: 13.3
total_height_m: 19.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001582
  review: pipeline/manual-review/73001582-REVIEW.md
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
source_script: pipeline/manual/73001582.py
model_file: models/oregon/multnomah/models-by-gers/582abab3-97fb-49f1-a775-2aa8e738cfc3.gltf
index: models/oregon/multnomah/index.yaml
---

# 73001582 — Pioneer Courthouse

520 SW Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `582abab3-97fb-49f1-a775-2aa8e738cfc3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001582.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Pilaster rhythm simplified to projecting centres + bands; cupola rebuilt form (absent in some photo eras) from text
- Render1: pediments/cupola read too small vs photo - pediment raised, cupola enlarged/lightened, ridge lowered

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)
