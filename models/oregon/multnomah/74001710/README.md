---
nrhp_ref: '74001710'
nrhp_refs_all:
- '74001710'
name: Portland Art Museum
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1219 SW Park Ave.
gers_id: 11d1e038-09de-4fc0-b36e-bd0e3dcf95fa
status: finished
publishable: true
held_reason: null
lon: -122.6836291
lat: 45.5162184
eave_height_m: 8.4
total_height_m: 9.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001710
  review: pipeline/manual-review/74001710-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Whole-block museum complex footprint; nominated wings + later additions inseparable
    in footprint
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable as whole-complex model, complex/mismatch flagged
    (not held). Script `pipeline/manual/74001710.py`, renders render1/render2/render3. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001710.py
model_file: models/oregon/multnomah/models-by-gers/11d1e038-09de-4fc0-b36e-bd0e3dcf95fa.gltf
index: models/oregon/multnomah/index.yaml
---

# 74001710 — Portland Art Museum

1219 SW Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `11d1e038-09de-4fc0-b36e-bd0e3dcf95fa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001710.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Whole-block museum complex footprint; nominated wings + later additions inseparable in footprint

## Gaps

- COMPLEX: footprint is entire current museum block incl. Madison and any post-1974 infill; wings cannot be separated from footprint, modelled as one brick mass with monitors - later fabric not distinguished
- Only one exterior nomination photo (NE); south/west openings from text description, counts estimated
- Sculpture courts (internal/open) not cut into footprint mass

## Judge / review summary

Review verdicts: Verdict: publishable as whole-complex model, complex/mismatch flagged (not held). Script `pipeline/manual/74001710.py`, renders render1/render2/render3. independentReview: recorded (separate agent)
