---
nrhp_ref: '75001595'
nrhp_refs_all:
- '75001595'
name: Union Station
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: NW 6th Ave.
gers_id: 7aa36adb-07b3-466d-a48e-c8b07ec51583
status: finished
publishable: true
held_reason: null
lon: -122.6767644
lat: 45.5290114
eave_height_m: 8.6
total_height_m: 45.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001595
  review: pipeline/manual-review/75001595-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable, not held. independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/75001595.py
model_file: models/oregon/multnomah/models-by-gers/7aa36adb-07b3-466d-a48e-c8b07ec51583.gltf
index: models/oregon/multnomah/index.yaml
---

# 75001595 — Union Station

NW 6th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7aa36adb-07b3-466d-a48e-c8b07ec51583`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001595.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint is whole station complex incl sheds/platform edges; uniform 8.6m walls + single hip roof simplify varying 1-3st blocks; tower sited at front/apse end from photos, exact footprint bay not separable in polygon
- Overture heightM12.5 = main roof approx; tower 45.7 from text 150ft

## Judge / review summary

Review verdicts: Verdict: publishable, not held. independentReview: recorded (separate agent)
