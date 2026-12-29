---
nrhp_ref: '97000253'
nrhp_refs_all:
- '97000253'
name: Superior School
state: montana
county: Mineral
county_slug: mineral
city: Superior
address: River Rd., approximately .25 mi N of US 10
gers_id: ea16349d-f215-428b-a0e4-2ee1abc7eb04
status: finished
publishable: true
held_reason: null
lon: -114.89012167719997
lat: 47.19500984560004
eave_height_m: 7.6
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000253
  review: pipeline/manual-review/97000253-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000253.py
model_file: models/montana/mineral/models-by-gers/ea16349d-f215-428b-a0e4-2ee1abc7eb04.gltf
index: models/montana/mineral/index.yaml
---

# 97000253 — Superior School

River Rd., approximately .25 mi N of US 10, Superior, Mineral County, Montana.

Status **finished**. GERS `ea16349d-f215-428b-a0e4-2ee1abc7eb04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000253.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Merged complex footprint; main/gym/1947 zones simplified to single hip mass + tower/dormers
- Web lon corrected -114.89012, queue lon retained in metadata
- Boiler house not separately modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/97000253-REVIEW.md`._
