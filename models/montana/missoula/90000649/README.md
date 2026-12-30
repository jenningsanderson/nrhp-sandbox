---
nrhp_ref: '90000649'
nrhp_refs_all:
- '90000649'
name: Masonic Lodge
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 120--136 E. Broadway Ave.
gers_id: 630ae6af-d882-425b-a721-b68bba4a3d8a
status: finished
publishable: true
held_reason: null
lon: -113.99291568000001
lat: 46.87208927
eave_height_m: 16.03
total_height_m: 16.03
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000649.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000649.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000649
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000649.py
model_file: models/montana/missoula/models-by-gers/630ae6af-d882-425b-a721-b68bba4a3d8a.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99291568000001
  lat: 46.87208927
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000a0000001d44c6fe8d7f5cc0a243e048a06f4740c39904148f7f5cc03fb8f1dd9c6f47407e5b0b0e8a7f5cc0c3746be3996f4740a8813001897f5cc08c0d82339d6f47409d8026c2867f5cc06ac2514da46f4740e8ac05ac8b7f5cc0f20fb633a76f4740a06d35eb8c7f5cc047061445a36f474000ec376e8c7f5cc01e2b42fba26f474082b0ae658d7f5cc0d87047ee9f6f47401d44c6fe8d7f5cc0a243e048a06f4740
  bbox:
  - -113.9931078
  - 46.8718838
  - -113.9926
  - 46.8722901
  index_anchor_offset_m: 8.61
---

# 90000649 — Masonic Lodge

120--136 E. Broadway Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `630ae6af-d882-425b-a721-b68bba4a3d8a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000649.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story brick and terra cotta Beaux Arts commercial building with seven front second- and third-story bays separated by brick pilasters
- elaborate, crested, a terra cotta cornice
- Terra cotta globe finials are regularly placed atop the cornice
- Masonic shield is located at the center of the frieze
- two end bays of the upper two levels project out about one foot
- two-story-high arched second- and third-story window insets

## Gaps

- Shield modeled as discs, no lettering/inscription
- Scrolled bracket ornament simplified to stepped trim blocks
- East party-wall fenestration inferred sparse; west tripart windows from text (Photo p.1 oblique)
- Stories-vs-height conflict: Overture 16.03m kept for 3 tall stories per manifest

## Judge / review summary

_No judge/review summary recorded in index.yaml._
