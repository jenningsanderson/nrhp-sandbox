---
nrhp_ref: '90000282'
nrhp_refs_all:
- '90000282'
name: Voorhies, Amos E., House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 421 NW. B St.
gers_id: d2ef80b2-09de-4aa9-857b-0cbb70f05779
status: finished
publishable: true
held_reason: null
lon: -123.32965286000001
lat: 42.44419286
eave_height_m: 6.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000282
  review: pipeline/manual-review/90000282-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000282.py
model_file: models/oregon/josephine/models-by-gers/d2ef80b2-09de-4aa9-857b-0cbb70f05779.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32965286000001
  lat: 42.44419286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000064f668601ad55ec0900d49d2da38454059260d7f17d55ec08b6ab697d9384540ad83280417d55ec001f1040cdc384540b75384e519d55ec006949746dd38454064f668601ad55ec0900d49d2da384540
  bbox:
  - -123.3297349
  - 42.4441404
  - -123.3295298
  - 42.4442528
  index_anchor_offset_m: 1.74
---

# 90000282 — Voorhies, Amos E., House

421 NW. B St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `d2ef80b2-09de-4aa9-857b-0cbb70f05779`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000282.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
