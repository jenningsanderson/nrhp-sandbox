---
nrhp_ref: '13000995'
nrhp_refs_all:
- '13000995'
name: Barksdale House
state: washington
county: King
county_slug: king
city: Seattle
address: 13226 42nd Ave.
gers_id: ceaead75-987f-4164-be4c-5870d7214b25
status: finished
publishable: true
held_reason: null
lon: -122.2819062
lat: 47.7256115
eave_height_m: 3.15
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000995
  review: pipeline/manual-review/13000995-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: Footprint 279m2 incl. decks vs 201m2 main floor; bbox matches S7 60x65ft.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review
    not claimed) judgeSelfCheck: features=3.5, footprint=3.5, massing=3.0, materials=4.0, openings=3.5
    reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/13000995.py
model_file: models/washington/king/models-by-gers/ceaead75-987f-4164-be4c-5870d7214b25.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.2819062
  lat: 47.7256115
  method: footprint-ring-vertex-mean, closing vertex excluded (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 01030000000100000010000000a7eb89ae0b925ec047979240dedc474067da594f08925ec06b11514cdedc4740f078495208925ec0701008cfdfdc4740f6f065a208925ec0db5031cedfdc47408b822a7f08925ec06f0ad05be1dc4740d1cf2fa509925ec02772778ce1dc4740fb4edda609925ec09ed0eb4fe2dc4740609e84880a925ec0b69cf0b7e2dc4740891d328a0a925ec05cdb25bbe3dc47403b91bb630c925ec0b5de6fb4e3dc4740be13b35e0c925ec039252026e1dc4740822678f90c925ec010a67224e1dc4740e778bb140d925ec06a673d21e0dc474065c8b1f50c925ec05211024ddfdc47409bcaa2b00b925ec03acf3351dfdc4740a7eb89ae0b925ec047979240dedc4740
  bbox:
  - -122.2820484
  - 47.7255326
  - -122.2817572
  - 47.7256998
  index_anchor_offset_m: 0.0
---

# 13000995 — Barksdale House

13226 42nd Ave., Seattle, King County, Washington.

Status **finished**. GERS `ceaead75-987f-4164-be4c-5870d7214b25`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000995.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 279m2 incl. decks vs 201m2 main floor; bbox matches S7 60x65ft.

## Gaps

- Roof planes merge; exact differing slopes simplified
- Vertical siding approximated by clapboard texture
- Overture h4.09 low vs gable ridges

## Judge / review summary

Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review not claimed) judgeSelfCheck: features=3.5, footprint=3.5, massing=3.0, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
