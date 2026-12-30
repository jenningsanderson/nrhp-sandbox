---
nrhp_ref: '96000618'
nrhp_refs_all:
- '96000618'
name: Woodmen of the World Hall
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 291 W. 8th Ave.
gers_id: e8567578-a6bd-45b4-adf2-5546fab3c008
status: finished
publishable: true
held_reason: null
lon: -123.09711641999999
lat: 44.0512071
eave_height_m: 6.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000618
  review: pipeline/manual-review/96000618-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000618.py
model_file: models/oregon/lane/models-by-gers/e8567578-a6bd-45b4-adf2-5546fab3c008.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09711641999999
  lat: 44.0512071
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007ed23f7738c65ec0273f98ca91064640d7d5897038c65ec0f04a372e880646401a75633035c65ec06dc83f33880646408bd1843735c65ec00ffdc9ce910646407ed23f7738c65ec0273f98ca91064640
  bbox:
  - -123.0971964
  - 44.0510309
  - -123.0969964
  - 44.0513247
  index_anchor_offset_m: 3.6
---

# 96000618 — Woodmen of the World Hall

291 W. 8th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `e8567578-a6bd-45b4-adf2-5546fab3c008`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000618.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
