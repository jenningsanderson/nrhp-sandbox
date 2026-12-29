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
lon: -106.4452968
lat: 48.0100793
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
