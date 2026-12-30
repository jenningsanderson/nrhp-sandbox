---
nrhp_ref: '82003746'
nrhp_refs_all:
- '82003746'
name: Waldo Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 431--433 SW 2nd Ave.
gers_id: 9385250b-041c-4071-82be-884e94b2021a
status: finished
publishable: true
held_reason: null
lon: -122.67399135714287
lat: 45.5195355
eave_height_m: 13.8
total_height_m: 14.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003746
  review: pipeline/manual-review/82003746-REVIEW.md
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
source_script: pipeline/manual/82003746.py
model_file: models/oregon/multnomah/models-by-gers/9385250b-041c-4071-82be-884e94b2021a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67399135714287
  lat: 45.5195355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d83f999020ab5ec04148163081c246403a94a12a26ab5ec03f0e942584c24640b07c4c5a27ab5ec0b3c178bc7fc246404e2844c021ab5ec0b4fbfac67cc246401355aea621ab5ec0d2ccee247dc24640723271ab20ab5ec07d7a6ccb80c24640d83f999020ab5ec04148163081c24640
  bbox:
  - -122.6742769
  - 45.5194329
  - -122.6738626
  - 45.5196578
  index_anchor_offset_m: 6.37
---

# 82003746 — Waldo Block

431--433 SW 2nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9385250b-041c-4071-82be-884e94b2021a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003746.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
