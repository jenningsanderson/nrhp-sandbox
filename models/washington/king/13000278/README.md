---
nrhp_ref: '13000278'
nrhp_refs_all:
- '13000278'
name: 1600 East John Street Apartments
state: washington
county: King
county_slug: king
city: Seattle
address: 1600 E. John St.
gers_id: 5e518202-d10c-4cef-8ab6-9a9742d85f2d
status: finished
publishable: true
held_reason: null
lon: -122.3122892
lat: 47.6217063
eave_height_m: 9.3
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000278
  review: pipeline/manual-review/13000278-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint fills south entry courtyard; model is U-shaped with courtyard empty.
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check;
    independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=3.5,
    massing=4.0, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/13000278.py
model_file: models/washington/king/models-by-gers/5e518202-d10c-4cef-8ab6-9a9742d85f2d.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.3122892
  lat: 47.6217063
  method: footprint-ring-vertex-mean, closing vertex excluded (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000fa0e7ee200945ec09d9d0c8e92cf4740faf774d000945ec0752acf728fcf4740c214e5d2f8935ec0c2233b808fcf4740c830dddaf8935ec0360eab2e96cf4740925f9a7df9935ec00c8ffd2c96cf4740f17edc7ef9935ec0067069eb96cf47407a008bfcfa935ec0b3710ee896cf4740862172fafa935ec0ae44454195cf47408956389300945ec0f50ab03495cf474000b8489000945ec0325de38e92cf4740fa0e7ee200945ec09d9d0c8e92cf4740
  bbox:
  - -122.312554
  - 47.6215652
  - -122.312062
  - 47.6217932
  index_anchor_offset_m: 0.0
---

# 13000278 — 1600 East John Street Apartments

1600 E. John St., Seattle, King County, Washington.

Status **finished**. GERS `5e518202-d10c-4cef-8ab6-9a9742d85f2d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000278.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint fills south entry courtyard; model is U-shaped with courtyard empty.

## Gaps

- Footprint fills entry courtyard (mismatch); courtyard landscaping not modeled
- Leaded-glass pattern simplified; roof heights from photo proportion, ML height 5.77m rejected

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=3.5, massing=4.0, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
