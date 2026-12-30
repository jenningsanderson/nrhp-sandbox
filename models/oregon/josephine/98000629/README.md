---
nrhp_ref: '98000629'
nrhp_refs_all:
- '98000629'
name: Dimmick-Judson House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 906 NE Eighth St.
gers_id: ba21c7cc-df61-4ae1-9368-302047babcc0
status: finished
publishable: true
held_reason: null
lon: -123.3202802
lat: 42.44639971111111
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000629
  review: pipeline/manual-review/98000629-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98000629.py
model_file: models/oregon/josephine/models-by-gers/ba21c7cc-df61-4ae1-9368-302047babcc0.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.3202802
  lat: 42.44639971111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000000c699e6d7fd45ec0648cb4f924394540f4f5211480d45ec0ed6fbf3225394540ee91729c80d45ec05a6034d021394540830fcaa07fd45ec0784bcd792139454059a725b17fd45ec0607fc81121394540fba188fb7ed45ec0c65eded22039454060c9552c7ed45ec0220db8f82539454042c417377fd45ec0819f2754263945400c699e6d7fd45ec0648cb4f924394540
  bbox:
  - -123.3203498
  - 42.4463142
  - -123.320201
  - 42.4464822
  index_anchor_offset_m: 0.79
---

# 98000629 — Dimmick-Judson House

906 NE Eighth St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `ba21c7cc-df61-4ae1-9368-302047babcc0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000629.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
