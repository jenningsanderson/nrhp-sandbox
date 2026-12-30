---
nrhp_ref: '91000370'
nrhp_refs_all:
- '91000370'
name: Ebeling, William, House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 704 N. Crow Ave.
gers_id: d4aa69b6-5e9f-4a3a-a6bf-499705f62242
status: finished
publishable: true
held_reason: null
lon: -107.60934176
lat: 45.73548546
eave_height_m: 4.27
total_height_m: 8.42
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000370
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
  footprint_mismatch: 'Minor: ML rectangle 12.71x10.23m used as-is, split porch x[-6.4,-3.85] / main x[-3.85,4.55]
    / rear addition x[4.55,6.4] (interpretation); front is west per photo caption ''Front of House, Facing
    east''.'
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000370.py
model_file: models/montana/big_horn/models-by-gers/d4aa69b6-5e9f-4a3a-a6bf-499705f62242.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.60934176
  lat: 45.73548546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000007e6c3766fee65ac01679a3a025de46401196671401e75ac0e1c1058f25de46404d3beb0901e75ac01885138722de46408471265cfee65ac04e3cb19822de46407e6c3766fee65ac01679a3a025de4640
  bbox:
  - -107.6094409
  - 45.7354287
  - -107.6092749
  - 45.7355233
  index_anchor_offset_m: 1.63
---

# 91000370 — Ebeling, William, House

704 N. Crow Ave., Hardin, Big Horn County, Montana.

Status **finished**. GERS `d4aa69b6-5e9f-4a3a-a6bf-499705f62242`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000370.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This one story, Craftsman style residence was built in 1914
- sided with rusticated cast stone concrete blocks. The house has an end-gable roof with asphalt shingles
- A wide gabled porch is centered on the front elevation
- porch roof is supported by smooth, square-section, concrete block columns which contrast with the ashlar-faced porch base. The columns have simple flared capitals
- The gable ends of the house and porch have clapboard siding and knee-braced brackets. Eaves have ornamental exposed rafters
- centrallylocated brick chimney has a corbelled top

## Footprint mismatch

Minor: ML rectangle 12.71x10.23m used as-is, split porch x[-6.4,-3.85] / main x[-3.85,4.55] / rear addition x[4.55,6.4] (interpretation); front is west per photo caption 'Front of House, Facing east'.

## Gaps

- Side/rear window counts inference (photos show front + rear only); porch/main/rear-addition split of ML rectangle is interpretation
- Cast-stone/clapboard tones inference from B&W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
