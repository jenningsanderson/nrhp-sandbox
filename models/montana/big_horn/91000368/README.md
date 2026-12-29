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
lon: -107.6108606
lat: 45.7345095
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
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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
