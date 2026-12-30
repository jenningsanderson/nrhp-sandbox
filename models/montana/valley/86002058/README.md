---
nrhp_ref: '86002058'
nrhp_refs_all:
- '86002058'
name: Administration Building
state: montana
county: Valley
county_slug: valley
city: Fort Peck
address: E. Kansas Ave.
gers_id: 62c541be-a4a4-43be-8e98-df7d186cc84a
status: finished
publishable: true
held_reason: null
lon: -106.44532391578947
lat: 48.01009632631579
eave_height_m: 5.02
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002058
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002058.py
model_file: models/montana/valley/models-by-gers/62c541be-a4a4-43be-8e98-df7d186cc84a.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.44532391578947
  lat: 48.01009632631579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000001300000084d382177d9c5ac0b1dcd26a480148401f7b07897e9c5ac0d8158e7b4e0148403c91161d7f9c5ac03df5a33c4e0148403cbc8c07809c5ac05f494d165201484095c2723a7f9c5ac0d61d8b6d520148400c0adeeb7f9c5ac0b1694a5755014840f8167bd4849c5ac0c4f418405301484075801601849c5ac0a82f95c84f0148407cfe6ac4829c5ac042aca34f5001484035f680d4819c5ac097a201614c01484034aec964829c5ac02601c5234c0148403b151516819c5ac0537eada64601484006eb49aa809c5ac0b8e7f9d346014840ee66fcb17f9c5ac00db045c142014840652195bd809c5ac06729594e420148407d7d0805809c5ac09eec66463f014840a34bee667c9c5ac0746781d140014840bfd18e1b7e9c5ac0f31318fc4701484084d382177d9c5ac0b1dcd26a48014840
  bbox:
  - -106.4456073
  - 48.0097435
  - -106.4450929
  - 48.0104169
  index_anchor_offset_m: 2.76
---

# 86002058 — Administration Building

E. Kansas Ave., Fort Peck, Valley County, Montana.

Status **finished**. GERS `62c541be-a4a4-43be-8e98-df7d186cc84a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002058.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- FOOTPRINT SCOPE: 70.9m complex polygon vs text flanking dependencies/temporary wings removed; may include later wings. Dependencies modeled lower, fenestration inferred.
- Photo pitched gable roof overrides text parapeted wording; cupola confirmed both.
- Eave 7.0/ridge 10.3/finial 13.6m photo proportion; ML 5.02m rejected.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
