---
nrhp_ref: '97000125'
nrhp_refs_all:
- '97000125'
name: Marshfield City Hall
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 375 W. Central Ave.
gers_id: 07c8a12d-0ca1-4bb3-922e-bfec1f15efcd
status: finished
publishable: true
held_reason: null
lon: -124.21577199999999
lat: 43.36773044
eave_height_m: 10.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000125
  review: pipeline/manual-review/97000125-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 709m2 vs Sec7 roughly 95ft square (~838m2); fire-department south section/annex
    history may explain, retained publishable with discrepancy noted
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/97000125.py
model_file: models/oregon/coos/models-by-gers/07c8a12d-0ca1-4bb3-922e-bfec1f15efcd.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21577199999999
  lat: 43.36773044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000091555bfbcc0d5fc04f9bccd314af45401d120885d20d5fc0de55b4de14af45408e6e298cd20d5fc0d064ff3c0daf4540cd11e802cd0d5fc0acea40310daf454091555bfbcc0d5fc04f9bccd314af4540
  bbox:
  - -124.2159758
  - 43.3675901
  - -124.2156361
  - 43.3678244
  index_anchor_offset_m: 3.76
---

# 97000125 — Marshfield City Hall

375 W. Central Ave., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `07c8a12d-0ca1-4bb3-922e-bfec1f15efcd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 709m2 vs Sec7 roughly 95ft square (~838m2); fire-department south section/annex history may explain, retained publishable with discrepancy noted

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
