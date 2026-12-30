---
nrhp_ref: '00000462'
nrhp_refs_all:
- '00000462'
name: Big Elk Guard Station
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: FS Rd. 3706 approx. 5 mi. N. of Dead Indian Memorial Rd.
gers_id: 677e2f85-3779-4c1d-a0c3-e2b406fb0b20
status: finished
publishable: true
held_reason: null
lon: -122.35782088
lat: 42.359040660000005
eave_height_m: 3.5
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000462
  review: pipeline/manual-review/00000462-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/00000462.py
model_file: models/oregon/jackson/models-by-gers/677e2f85-3779-4c1d-a0c3-e2b406fb0b20.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.35782088
  lat: 42.359040660000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004fb16a10e6965ec0d0b46911f62d4540e30ee555e7965ec0ca8168f7f52d454030da3e3fe7965ec0bf3b4382f32d45409c7cc4f9e5965ec0c56e449cf32d45404fb16a10e6965ec0d0b46911f62d4540
  bbox:
  - -122.3578696
  - 42.3589938
  - -122.3577866
  - 42.3590719
  index_anchor_offset_m: 1.04
---

# 00000462 — Big Elk Guard Station

FS Rd. 3706 approx. 5 mi. N. of Dead Indian Memorial Rd., Ashland, Jackson County, Oregon.

Status **finished**. GERS `677e2f85-3779-4c1d-a0c3-e2b406fb0b20`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000462.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
