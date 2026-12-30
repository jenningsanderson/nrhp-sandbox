---
nrhp_ref: '97001673'
nrhp_refs_all:
- '97001673'
name: Agen Warehouse
state: washington
county: King
county_slug: king
city: Seattle
address: 1201 Western Ave.
gers_id: 1d7ac88b-9c70-46ff-8e44-0881919c95e2
status: finished
publishable: true
held_reason: null
lon: -122.3392203
lat: 47.6058069
eave_height_m: 23.6
total_height_m: 26.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001673
  review: pipeline/manual-review/97001673-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check;
    independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=4.5,
    massing=4.5, materials=4.0, openings=4.0 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/97001673.py
model_file: models/washington/king/models-by-gers/1d7ac88b-9c70-46ff-8e44-0881919c95e2.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.3392203
  lat: 47.6058069
  method: footprint-ring-vertex-mean, closing vertex excluded (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000800000035705177af955ec055ce28a787cd47400322c495b3955ec051f28f6390cd47408ceec5bcb3955ec03982af4390cd474097790668b6955ec0349d9d0c8ecd47409c8c2ac3b8955ec09b54d91c8ccd4740888b9246bb955ec048a46dfc89cd4740b4eb3944b7955ec076d1a11d81cd474035705177af955ec055ce28a787cd4740
  bbox:
  - -122.3395554
  - 47.6055028
  - -122.3388346
  - 47.6059689
  index_anchor_offset_m: 0.0
---

# 97001673 — Agen Warehouse

1201 Western Ave., Seattle, King County, Washington.

Status **finished**. GERS `1d7ac88b-9c70-46ff-8e44-0881919c95e2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97001673.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Tile diamond ornament simplified to spandrel bands; awnings simplified

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=4.5, massing=4.5, materials=4.0, openings=4.0 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
