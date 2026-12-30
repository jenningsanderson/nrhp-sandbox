---
nrhp_ref: 08001219
nrhp_refs_all:
- 08001219
name: Beck, Alice, Cabin
state: montana
county: Flathead
county_slug: flathead
city: Lake McDonald
address: S. of Kelly's Camp Rd., E. of McDonald Creek., Glacier National Park
gers_id: ebbdab5f-6a69-4e33-9613-c4f05aed09fd
status: finished
publishable: true
held_reason: null
lon: -113.86882247999999
lat: 48.630846680000005
eave_height_m: 3.1
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001219
  review: pipeline/manual-review/08001219-REVIEW.md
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
  footprint_mismatch: Footprint 19.1x9.1m rect = cabin+additions envelope; garage excluded
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/08001219.py
model_file: models/montana/flathead/models-by-gers/ebbdab5f-6a69-4e33-9613-c4f05aed09fd.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.86882247999999
  lat: 48.630846680000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000c811c6aa9c775cc0334d7dc5bf5048409890c5ec9b775cc0464e1542bd50484012ead8f797775cc00f49884dbf504840416bd9b598775cc0fc47f0d0c1504840c811c6aa9c775cc0334d7dc5bf504840
  bbox:
  - -113.8689372
  - 48.6307757
  - -113.8686504
  - 48.6309148
  index_anchor_offset_m: 14.19
---

# 08001219 — Beck, Alice, Cabin

S. of Kelly's Camp Rd., E. of McDonald Creek., Glacier National Park, Lake McDonald, Flathead County, Montana.

Status **finished**. GERS `ebbdab5f-6a69-4e33-9613-c4f05aed09fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001219.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.1x9.1m rect = cabin+additions envelope; garage excluded

## Gaps

- Screening rendered as open porch; log notching via stripes
- 19.1m footprint includes additions; main/addition split inferred

## Judge / review summary

independentReview: recorded (separate agent)
