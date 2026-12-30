---
nrhp_ref: '16000829'
nrhp_refs_all:
- '16000829'
name: 1926 Model Brick Home
state: washington
county: King
county_slug: king
city: Seattle
address: 2600 E. Montlake Pl.
gers_id: 81e5b3fa-d03e-4368-bfd0-982a954fb479
status: finished
publishable: true
held_reason: null
lon: -122.3028336
lat: 47.6433646
eave_height_m: 3.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000829
  review: pipeline/manual-review/16000829-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint depth 9.2m vs nomination 22ft (6.7m); width matches.
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check;
    independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=3.0,
    massing=3.5, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/16000829.py
model_file: models/washington/king/models-by-gers/81e5b3fa-d03e-4368-bfd0-982a954fb479.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.3028336
  lat: 47.6433646
  method: footprint-ring-vertex-mean, closing vertex excluded (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 01030000000100000005000000aa398abd61935ec060e234e95bd24740f7feab3363935ec025d0bb0c5ad24740f8d6d18261935ec080c5d0a057d24740ab11b00c60935ec0bad7497d59d24740aa398abd61935ec060e234e95bd24740
  bbox:
  - -122.3029298
  - 47.6432992
  - -122.3027374
  - 47.6434299
  index_anchor_offset_m: 0.0
---

# 16000829 — 1926 Model Brick Home

2600 E. Montlake Pl., Seattle, King County, Washington.

Status **finished**. GERS `81e5b3fa-d03e-4368-bfd0-982a954fb479`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000829.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint depth 9.2m vs nomination 22ft (6.7m); width matches.

## Gaps

- Footprint depth oversize vs nomination 22ft (mismatch); sculpted on full footprint depth
- Skintled brick texture simplified; basement/garage level compressed

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=3.0, massing=3.5, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
