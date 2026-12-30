---
nrhp_ref: '11000701'
nrhp_refs_all:
- '11000701'
name: Carlton Community Church
state: montana
county: Missoula
county_slug: missoula
city: Florence
address: 20075 Old MT 93
gers_id: fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d
status: finished
publishable: true
held_reason: null
lon: -114.07983254000001
lat: 46.68075226
eave_height_m: 3.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000701.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000701.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000701
  review: pipeline/manual-review/11000701-REVIEW.md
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
source_script: pipeline/manual/11000701.py
model_file: models/montana/missoula/models-by-gers/fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.07983254000001
  lat: 46.68075226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 010300000001000000050000002085a1c41d855cc000153367225747404a7a185a1d855cc042380b20215747405e81e84919855cc04779419f23574740348c71b419855cc0709692e5245747402085a1c41d855cc00015336722574740
  bbox:
  - -114.0799419
  - 46.6806984
  - -114.0796685
  - 46.6808135
  index_anchor_offset_m: 19.46
---

# 11000701 — Carlton Community Church

20075 Old MT 93, Florence, Missoula County, Montana.

Status **finished**. GERS `fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000701.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- ML footprint 20.7x4.7m narrower than nominal 52x24ft church; labelled
- Photos PDF not digitized; Text PDF exterior photos pp23-24 used as substitute
- Stained-glass lancets simplified, no photo textures

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/11000701-REVIEW.md`._
