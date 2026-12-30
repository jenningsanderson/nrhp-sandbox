---
nrhp_ref: '87000403'
nrhp_refs_all:
- '87000403'
name: Palmer House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 600 Ferry St.
gers_id: ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c
status: finished
publishable: true
held_reason: null
lon: -123.07968311111111
lat: 45.217973444444446
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000403
  review: pipeline/manual-review/87000403-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000403.py
model_file: models/oregon/yamhill/models-by-gers/ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07968311111111
  lat: 45.217973444444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000008d2ac3b81bc55ec007b7b585e79b46403447567e19c55ec0c172840ce49b46407079ac1919c55ec0c72fbc92e49b4640d672672618c55ec0276c3f19e39b4640dd7d8e8f16c55ec09d685721e59b464029b3412619c55ec0b8e52329e99b46405ef415a419c55ec071395e81e89b46401cebe2361ac55ec03bc43f6ce99b46408d2ac3b81bc55ec007b7b585e79b4640
  bbox:
  - -123.079817
  - 45.217868
  - -123.079502
  - 45.218061
  index_anchor_offset_m: 2.0
---

# 87000403 — Palmer House

600 Ferry St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000403.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
