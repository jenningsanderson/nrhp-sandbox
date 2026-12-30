---
nrhp_ref: '86003672'
nrhp_refs_all:
- '86003672'
name: Christ Episcopal Church and Rectory
state: montana
county: Madison
county_slug: madison
city: Sheridan
address: SW jct. of Poppleton and Main Sts.
gers_id: 4532be32-6bd9-4c41-ac13-f45660d4b4e3
status: finished
publishable: true
held_reason: null
lon: -112.19679599999999
lat: 45.453531428571424
eave_height_m: 5.29
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003672.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003672.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003672
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003672.py
model_file: models/montana/madison/models-by-gers/4532be32-6bd9-4c41-ac13-f45660d4b4e3.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -112.19679599999999
  lat: 45.453531428571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000f9872d3d9a0c5cc0ffe89b340dba46400b0dc4b2990c5cc01f6adb300aba464007d2c5a6950c5cc01e3691990bba4640d7338463960c5cc04b1e4fcb0fba464059de550f980c5cc0a56950340fba464077f700dd970c5cc0580053060eba4640f9872d3d9a0c5cc0ffe89b340dba4640
  bbox:
  - -112.196914
  - 45.453436
  - -112.196634
  - 45.453607
  index_anchor_offset_m: 3.54
---

# 86003672 — Christ Episcopal Church and Rectory

SW jct. of Poppleton and Main Sts., Sheridan, Madison County, Montana.

Status **finished**. GERS `4532be32-6bd9-4c41-ac13-f45660d4b4e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003672.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The one story gable roofed church was built in 1896 with local granite stone
- rectangular-shaped building with two gable projections facing east toward Main St
- steep gable roof with a tall corbeled brick chimney on the east pitch
- An open bell tower with a slotted balustrade and hipped roof was added in May 1901
- Tripled stained glass, lancet windows are located between the two projecting gables
- main, south gable end features tripled, leaded glass windows and a large circular stained glass window above

## Gaps

- FOOTPRINT PARTIAL/MERGED: ML polygon = church east block + noncontributing parish hall west lobe merged (text 20ft gaps absent); rectory separate footprint ~20m west excluded, coordinator needs separate GERS/model.
- Heights photo-ratio; ML 5.29m merged mean superseded. Bell position, parish plan, shingle pattern inferred/simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
