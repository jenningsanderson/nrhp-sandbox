---
nrhp_ref: '91000735'
nrhp_refs_all:
- '91000735'
name: Williams, John and Ann, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 205 Church St.
gers_id: 1cc1fc2b-ab3a-4c89-8890-024ec868ef7b
status: finished
publishable: true
held_reason: null
lon: -114.09228530000001
lat: 46.510767188888885
eave_height_m: 5.56
total_height_m: 5.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000735
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000735.py
model_file: models/montana/ravalli/models-by-gers/1cc1fc2b-ab3a-4c89-8890-024ec868ef7b.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09228530000001
  lat: 46.510767188888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000059220670e9855cc01b796a3f634147408e35c8c9e9855cc075b6364360414740d68ba19ce8855cc0f3d71a0060414740dca799a4e8855cc005b9d5bd5f4147405a87fe64e7855cc09a1c88765f414740b38a485ee7855cc0b7bf69b05f414740f04c0dd9e5855cc0d5aa025a5f4147405b1a097ee5855cc04be9995e6241474059220670e9855cc01b796a3f63414740
  bbox:
  - -114.0923943
  - 46.5107224
  - -114.0921321
  - 46.5108413
  index_anchor_offset_m: 2.38
---

# 91000735 — Williams, John and Ann, House

205 Church St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `1cc1fc2b-ab3a-4c89-8890-024ec868ef7b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000735.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- COMPASS CONFLICT: text east-front porch (4 columns east/1 north) vs footprint north edge 18.7m long + photo caption north+east; model puts long porched elevation north with east wrap. Coordinator confirm orientation vs Church St.
- Eave 3.6m/ridge 5.65m photo proportion; ML 5.56m treated near-ridge.
- Contributing rear outbuilding shed not in footprint polygon, excluded; porch/core splits approximate, south/east rhythm partly inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
