---
nrhp_ref: '99000703'
nrhp_refs_all:
- '99000703'
name: Rand Ranger Station
state: oregon
county: Josephine
county_slug: josephine
city: Merlin
address: 14335 Galice Rd.
gers_id: 42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687
status: finished
publishable: true
held_reason: null
lon: -123.58436362
lat: 42.597990499999995
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000703
  review: pipeline/manual-review/99000703-REVIEW.md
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
source_script: pipeline/manual/99000703.py
model_file: models/oregon/josephine/models-by-gers/42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.58436362
  lat: 42.597990499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008a6a5bde66e55ec06633e25d894c4540baaf141365e55ec0e3defc86894c4540d83bed3a65e55ec0e1b8e7548d4c454072569f0667e55ec0640dcd2b8d4c45408a6a5bde66e55ec06633e25d894c4540
  bbox:
  - -123.5844132
  - 42.5979421
  - -123.5842941
  - 42.5980631
  index_anchor_offset_m: 1.57
---

# 99000703 — Rand Ranger Station

14335 Galice Rd., Merlin, Josephine County, Oregon.

Status **finished**. GERS `42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000703.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
