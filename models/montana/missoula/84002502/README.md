---
nrhp_ref: '84002502'
nrhp_refs_all:
- '84002502'
name: Johnston, John S., House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 412 W. Alder St.
gers_id: 60ed2286-8ddb-45f6-81cc-7a6dd7ba9247
status: finished
publishable: true
held_reason: null
lon: -113.99681493333333
lat: 46.876721044444444
eave_height_m: 7.2
total_height_m: 10.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002502
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/84002502.py
model_file: models/montana/missoula/models-by-gers/60ed2286-8ddb-45f6-81cc-7a6dd7ba9247.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99681493333333
  lat: 46.876721044444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000090000008c811a63cc7f5cc060e7a6cd387047405c87b4d7cc7f5cc04e06ec0f39704740976eb7c9cd7f5cc0fc1301f33570474062eeff88cb7f5cc03e37d9ab34704740810a4790ca7f5cc0ae9e93de37704740a40e3c08cb7f5cc05afc5c2338704740f2f33a3dca7f5cc04d2ec6c03a704740336a6391cb7f5cc0054eb6813b7047408c811a63cc7f5cc060e7a6cd38704740
  bbox:
  - -113.9969353
  - 46.8766074
  - -113.9967187
  - 46.876816
  index_anchor_offset_m: 1.53
---

# 84002502 — Johnston, John S., House

412 W. Alder St., Missoula, Missoula County, Montana.

Status **finished**. GERS `60ed2286-8ddb-45f6-81cc-7a6dd7ba9247`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002502.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story corner turret with conical roof and decorative finial
- triple intersecting two story, gabled masses under the hipped roof
- two, first floor bay windows
- wide balustraded porch with roof balcony wraps around the southeast corner
- porch features Doric support columns and lattice work below the deck
- turret windows are curved; three windows are set on the first floor of the turret, with a pair of windows above

## Gaps

- Heights by photo proportion; manifest generic total 15.59m rejected, turret cone+finial 10.75m estimated
- Exact intersecting-gable geometry simplified (hip + 3 gabled masses); unseen north/east fenestration inferred
- Turret curved sash approximated by flat panes on the arc
- Porch lattice simplified to panel + railing balusters

## Judge / review summary

_No judge/review summary recorded in index.yaml._
