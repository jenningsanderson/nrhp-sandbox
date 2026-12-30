---
nrhp_ref: '00001522'
nrhp_refs_all:
- '00001522'
name: Branscombe Automobile Machine Shop
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 125 West Commercial
gers_id: faeb387e-f940-4e50-98f4-bad408a09482
status: finished
publishable: true
held_reason: null
lon: -112.95355036000001
lat: 46.130227979999994
eave_height_m: 7.2
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001522
  review: pipeline/manual-review/00001522-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001522.py
model_file: models/montana/deer_lodge/models-by-gers/faeb387e-f940-4e50-98f4-bad408a09482.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95355036000001
  lat: 46.130227979999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 0103000000010000000500000002b9c491073d5cc0be6d01fcae10474078149d1b093d5cc0c834e4e9a6104740bbf89111063d5cc01cc3adcca5104740459db987043d5cc012fccadead10474002b9c491073d5cc0be6d01fcae104740
  bbox:
  - -112.9536809
  - 46.1300598
  - -112.9534015
  - 46.1303401
  index_anchor_offset_m: 232.83
---

# 00001522 — Branscombe Automobile Machine Shop

125 West Commercial, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `faeb387e-f940-4e50-98f4-bad408a09482`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001522.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint contains 115 W Commercial vs listed 125; also known 109 Hickory
- South 2-story addition zone inferred within single rectangle
- Diamond parapet panels approximated as blocks

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/00001522-REVIEW.md`._
