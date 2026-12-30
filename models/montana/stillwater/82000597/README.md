---
nrhp_ref: '82000597'
nrhp_refs_all:
- '100004277'
- '82000597'
name: Norton, W. H., House
state: montana
county: Stillwater
county_slug: stillwater
city: Columbus
address: 3rd Ave.
gers_id: fa0c2d6d-f0c9-4a25-b19a-8b9430468138
status: finished
publishable: true
held_reason: null
lon: -109.25364551818183
lat: 45.64097030909091
eave_height_m: 6.22
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000597
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture polygon (fa0c2d6d, provisional/low) is named ''Stillwater County
    Courthouse'' in Overture and is the 31x26m courthouse; the Norton House stands on the courthouse grounds
    at the NW corner of the block. Model is the house only, placed at NW portion of footprint aligned
    to courthouse grid; courthouse mass not modeled. Join needs a separate house footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82000597.py
model_file: models/montana/stillwater/models-by-gers/fa0c2d6d-f0c9-4a25-b19a-8b9430468138.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.25364551818183
  lat: 45.64097030909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000ed365e703c505bc0b71cf9cd0ed246404b395fec3d505bc07541d8840fd24640b600231e3f505bc0e30973710ad246402e6b07c83c505bc031934d5e09d24640705a95e93c505bc0f01989d008d24640c4471f4e3b505bc08bf8f31208d24640d656ec2f3b505bc01338239408d24640060fd3be39505bc00e4dd9e907d2464013a91f8a38505bc0823d810b0dd24640d1feac9e38505bc064f6c3190dd24640ed365e703c505bc0b71cf9cd0ed24640
  bbox:
  - -109.2538524
  - 45.6408665
  - -109.2534509
  - 45.6410986
  index_anchor_offset_m: 1.52
---

# 82000597 — Norton, W. H., House

3rd Ave., Columbus, Stillwater County, Montana.

Status **finished**. GERS `fa0c2d6d-f0c9-4a25-b19a-8b9430468138`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82000597.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story residence of brick bearing wall construction erected in 1899 by W. H. Norton
- south or front facade has a centrally located, two story wooden porch
- both levels have railings and turned spindles; decorative bracketing accents the porch supports
- wood shingled roof is a combination of the gabled form set in a modified Mansard roof
- 2 gable roofed dormers cut in at the eave line on the east and west sides; delicate cut-outs decorate the gables
- tall, 2/2 double hung windows set in low arched heads of a double row of brick headers

## Footprint mismatch

MAJOR: Overture polygon (fa0c2d6d, provisional/low) is named 'Stillwater County Courthouse' in Overture and is the 31x26m courthouse; the Norton House stands on the courthouse grounds at the NW corner of the block. Model is the house only, placed at NW portion of footprint aligned to courthouse grid; courthouse mass not modeled. Join needs a separate house footprint.

## Gaps

- FOOTPRINT/JOIN WRONG: matched polygon is Stillwater County Courthouse, not the house - see footprintMismatch
- House dimensions estimated from photo proportion (main 9.0x11.5m, wing 7.0x4.5m); no dimensions in nomination
- Heights estimated (mansard spring 6.0m, gable peak 9.7m, chimneys 10.3m); manifest 6.22/12.32m are courthouse ML values, rejected
- Turned spindles/brackets simplified to square balusters/blocks; dormer cut-outs as discs

## Judge / review summary

_No judge/review summary recorded in index.yaml._
