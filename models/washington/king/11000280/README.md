---
nrhp_ref: '11000280'
nrhp_refs_all:
- '11000280'
name: Allen, John B., School
state: washington
county: King
county_slug: king
city: Seattle
address: 6532 Phinney Ave. N.
gers_id: 0cbcf819-05c9-4e41-9906-fe9ae1296f1e
status: finished
publishable: true
held_reason: null
lon: -122.3540016
lat: 47.677066
eave_height_m: 10.6
total_height_m: 15.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000280
  review: pipeline/manual-review/11000280-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint ~28% oversize vs S7 dims; orientation/S entry projection correct.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review
    not claimed) judgeSelfCheck: features=3.5, footprint=3.0, massing=3.5, materials=3.5, openings=4.0
    reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/11000280.py
model_file: models/washington/king/models-by-gers/0cbcf819-05c9-4e41-9906-fe9ae1296f1e.gltf
index: models/washington/king/index.yaml
---

# 11000280 — Allen, John B., School

6532 Phinney Ave. N., Seattle, King County, Washington.

Status **finished**. GERS `0cbcf819-05c9-4e41-9906-fe9ae1296f1e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000280.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint ~28% oversize vs S7 dims; orientation/S entry projection correct.

## Gaps

- 1918 brick building + siren not in matched footprint, not modelled
- Footprint 700m2 vs S7 66x89ft/546m2 (~28% oversize)
- Basement painted brick rendered dark; yellow sash not separate material

## Judge / review summary

Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review not claimed) judgeSelfCheck: features=3.5, footprint=3.0, massing=3.5, materials=3.5, openings=4.0 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
