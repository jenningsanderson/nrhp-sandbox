---
nrhp_ref: '94000906'
nrhp_refs_all:
- '94000906'
name: O'Neil Lumber Company Office
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 424 Main St.
gers_id: 0287a486-937a-4422-a96f-a59a178b7785
status: finished
publishable: true
held_reason: null
lon: -114.31254942000001
lat: 48.1944425
eave_height_m: 6.9
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000906
  review: pipeline/manual-review/94000906-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Independent review recorded in judge_summary but no verdict or rubric scores; sculpting
    package verdict UNJUDGED (no JUDGE.md). Status field is separate.
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94000906.py
model_file: models/montana/flathead/models-by-gers/0287a486-937a-4422-a96f-a59a178b7785.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31254942000001
  lat: 48.1944425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000777bb548ff935cc032fa1bfee41848401cdc8c8903945cc0b5b05d90e31848403494241903945cc081199d3de11848408f334dd8fe935cc0fd625babe2184840777bb548ff935cc032fa1bfee4184840
  bbox:
  - -114.3127159
  - 48.1943738
  - -114.3124295
  - 48.1944883
  index_anchor_offset_m: 26.12
---

# 94000906 — O'Neil Lumber Company Office

424 Main St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `0287a486-937a-4422-a96f-a59a178b7785`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000906.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Painted wall sign not reproduced (no textures)
- Rear wing gable sits over rear third per text; exact junction inferred

## Judge / review summary

independentReview: recorded (separate agent)
