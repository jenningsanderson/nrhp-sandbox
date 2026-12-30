---
nrhp_ref: '79002536'
nrhp_refs_all:
- '79002536'
name: Ballard-Howe House
state: washington
county: King
county_slug: king
city: Seattle
address: 22 W. Highland Dr.
gers_id: 78cb0186-bfe8-4d5c-b029-b83368531912
status: finished
publishable: true
held_reason: null
lon: -122.35757258947369
lat: 47.62985741052631
eave_height_m: 7.3
total_height_m: 10.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002536
  review: pipeline/manual-review/79002536-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint stepped incl. wings/portico; main 60x55ft per S7.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review
    not claimed) judgeSelfCheck: features=4.0, footprint=3.5, massing=3.5, materials=3.5, openings=3.5
    reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/79002536.py
model_file: models/washington/king/models-by-gers/78cb0186-bfe8-4d5c-b029-b83368531912.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.35757258947369
  lat: 47.62985741052631
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 01030000000100000013000000abfaa6fadf965ec0c7af69ef9dd0474058fc4bf7df965ec03188febfa0d047405d5ac3fbe0965ec05a07acc1a0d0474034db15fae0965ec06b6c6578a2d047401549055fe2965ec02aabe97aa2d04740aa08dc5fe2965ec07890e8afa1d047409738f240e4965ec0cb8e43b3a1d04740c1b79f42e4965ec01f65c405a0d047407905a227e5965ec0dea34808a0d04740a3844f29e5965ec05b559ba49ed047403830b951e4965ec09d1617a29ed0474062af6653e4965ec0c72533839dd04740c1ba3b7ce3965ec009e7ae809dd04740567a127de3965ec0bcd9d59a9cd04740516452e8e1965ec0d41ba4969cd04740bca47be7e1965ec07427d87f9dd047406376bb03e1965ec0b5e8537d9dd04740ceb6e402e1965ec0f12e17f19dd04740abfaa6fadf965ec0c7af69ef9dd04740
  bbox:
  - -122.3577369
  - 47.6297787
  - -122.3574198
  - 47.6299585
  index_anchor_offset_m: 0.67
---

# 79002536 — Ballard-Howe House

22 W. Highland Dr., Seattle, King County, Washington.

Status **finished**. GERS `78cb0186-bfe8-4d5c-b029-b83368531912`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002536.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint stepped incl. wings/portico; main 60x55ft per S7.

## Gaps

- Swan-neck pediment approximated
- Semicircular porch/balcony simplified discs
- Rear elevations inferred

## Judge / review summary

Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review not claimed) judgeSelfCheck: features=4.0, footprint=3.5, massing=3.5, materials=3.5, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
