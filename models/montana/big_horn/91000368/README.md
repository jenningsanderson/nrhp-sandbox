---
nrhp_ref: '91000368'
nrhp_refs_all:
- '91000368'
name: Burke, Thomas H., House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 604 N. Cody
gers_id: bc1395f3-e5ff-4823-8685-15eb7281528f
status: finished
publishable: true
held_reason: null
lon: -107.6108837142857
lat: 45.73453945714285
eave_height_m: 4.73
total_height_m: 8.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000368
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000368.py
model_file: models/montana/big_horn/models-by-gers/bc1395f3-e5ff-4823-8685-15eb7281528f.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.6108837142857
  lat: 45.73453945714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 01030000000100000007000000ff4a9d3619e75ac0b6977ed305de4640b1f270a719e75ac0f758fad005de46404cb7369e19e75ac058c9c7ee02de46406bc2ac0617e75ac06401b8fe02de4640ee5bad1317e75ac091e9753007de4640e708cf3a19e75ac044f0092307de4640ff4a9d3619e75ac0b6977ed305de4640
  bbox:
  - -107.6109408
  - 45.7344645
  - -107.6107804
  - 45.7345944
  index_anchor_offset_m: 3.77
---

# 91000368 — Burke, Thomas H., House

604 N. Cody, Hardin, Big Horn County, Montana.

Status **finished**. GERS `bc1395f3-e5ff-4823-8685-15eb7281528f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000368.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1.5-story residence, excellent example of Craftsman style
- clapboard siding; side gable roof has wood shingles, brackets and exposed rafters
- Upper portions of the gable ends have wood shingle siding
- large gabled dormer centrally-located on the front of the house
- full-width front porch set under the main body of the roof
- River cobbles with dark mortar comprise the base of the porch

## Gaps

- FOOTPRINT MISMATCH: ML footprint west strip (x-6.49..-4.47,y-6.9..2.85) undescribed in text/photos, sculpted as low rear ell; south polygonal bay omitted by footprint, sculpted proud of south face.
- Contributing garage at back of lot is separate building not in footprint, omitted.
- Screened porch section represented with pale panels; storm windows not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
