---
nrhp_ref: '86002783'
nrhp_refs_all:
- '86002783'
name: Bedard House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 207 Spruce St.
gers_id: e1f3d238-d657-49d5-8f26-b9232a35d748
status: finished
publishable: true
held_reason: null
lon: -115.34657108000002
lat: 47.59661236
eave_height_m: 4.25
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002783
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'ML footprint 18.0x9.9m: east short edge (9.9m) fits porch-front width (caption:
    looking west), but 18m depth overstates the house (likely merged shed/garage/vegetation; manifest
    join is low-confidence/provisional). Sculpted house+porch 13.5m deep from east edge, west strip of
    footprint left empty. Eave 4.4m/ridge 7.6m by photo proportion vs manifest ML 4.25/6.65m.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002783.py
model_file: models/montana/sanders/models-by-gers/e1f3d238-d657-49d5-8f26-b9232a35d748.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.34657108000002
  lat: 47.59661236
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ba2ccb7c2cd65cc08ea2186a5ecc47402347df4930d65cc09f7d9bb45fcc47401de32fd230d65cc08fa850dd5ccc4740e968b0042dd65cc0e90df7915bcc4740ba2ccb7c2cd65cc08ea2186a5ecc4740
  bbox:
  - -115.3467298
  - 47.5965445
  - -115.3464653
  - 47.5966707
  index_anchor_offset_m: 2.05
---

# 86002783 — Bedard House

207 Spruce St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `e1f3d238-d657-49d5-8f26-b9232a35d748`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002783.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular-shaped 1 1/2 story building is sheathed with narrow lap siding
- shallow gable roofed porch spanning the width of the main facade
- supported by three square brick columns that rest on cinder block piers
- hip roofed dormer with exposed rafter ends and paired two-light casement windows
- dormer located directly above bay window
- corbeled brick chimney pierces the center of the asphalt-shingled hip roof

## Footprint mismatch

ML footprint 18.0x9.9m: east short edge (9.9m) fits porch-front width (caption: looking west), but 18m depth overstates the house (likely merged shed/garage/vegetation; manifest join is low-confidence/provisional). Sculpted house+porch 13.5m deep from east edge, west strip of footprint left empty. Eave 4.4m/ridge 7.6m by photo proportion vs manifest ML 4.25/6.65m.

## Gaps

- Join is provisional/low-confidence in manifest - verify on ground/OSM
- Dormer radiating cames not modelled; paired casements simplified
- Porch railing solid panel vs wood railing in text; shrubs obscure base in photo
- North/rear fenestration from text only
- Garage (1939, north) and shed (west) not modelled - separate outbuildings

## Judge / review summary

_No judge/review summary recorded in index.yaml._
