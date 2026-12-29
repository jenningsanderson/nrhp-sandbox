---
nrhp_ref: '79003719'
nrhp_refs_all:
- '79003719'
name: Bielenberg, Nick J., House
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 801 Milwaukee Ave.
gers_id: 7db25337-4554-4155-98b7-fa4f0b231126
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003719.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003719.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003719
  review: pipeline/manual-review/79003719-REVIEW.md
quality:
  verdict: held
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'True'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79003719.py
model_file: models/montana/powell/models-by-gers/7db25337-4554-4155-98b7-fa4f0b231126.gltf
index: models/montana/powell/index.yaml
---

# 79003719 — Bielenberg, Nick J., House

801 Milwaukee Ave., Deer Lodge, Powell County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `7db25337-4554-4155-98b7-fa4f0b231126`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003719.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: 16.9x5.5m polygon too shallow for 10-room house + wraparound porch + octagonal bay; bay not modeled
- half-timbering represented by stucco trim color only
- brick garage (contributing) not matched footprint, not modeled
- dormer/front gable approximated with planar slopes; footprint held (see independentReview)

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/79003719-REVIEW.md`._
