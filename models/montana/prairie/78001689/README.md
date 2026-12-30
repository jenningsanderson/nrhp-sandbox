---
nrhp_ref: '78001689'
nrhp_refs_all:
- '78001689'
name: Grandey Elementary School
state: montana
county: Prairie
county_slug: prairie
city: Terry
address: Off U.S. 10
gers_id: 872030d9-6951-41f6-a6fa-9f3ac54239d2
status: finished
publishable: true
held_reason: null
lon: -105.30907154444445
lat: 46.79122198888889
eave_height_m: 5.77
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001689
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001689.py
model_file: models/montana/prairie/models-by-gers/872030d9-6951-41f6-a6fa-9f3ac54239d2.gltf
index: models/montana/prairie/index.yaml
anchor:
  lon: -105.30907154444445
  lat: 46.79122198888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000059411da0c5535ac0f1ed02ca4b65474051f9d7f2ca535ac0b0fe74a84b6547403fa5efdaca535ac0fbc8529044654740db58e432c9535ac08a833a9b4465474052baf42fc9535ac09074bcb8436547403b53e8bcc6535ac09cacacc8436547402f3201bfc6535ac060d67a7544654740b32d5e87c5535ac09b92077d4465474059411da0c5535ac0f1ed02ca4b654740
  bbox:
  - -105.309262
  - 46.7911292
  - -105.3089312
  - 46.7913754
  index_anchor_offset_m: 5.0
---

# 78001689 — Grandey Elementary School

Off U.S. 10, Terry, Prairie County, Montana.

Status **finished**. GERS `872030d9-6951-41f6-a6fa-9f3ac54239d2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001689.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story brick structure built of light buff colored brick
- accented with dark reddish brick bands and window caps
- main entrance in the symmetrical structure is located on the north (Park Street) with secondary entrances facing east and west
- measuring 77' 6" on the east and west sides and 75'6" on the north and south
- first level is approximately four feet below grade. A concrete foundation extends above grade to a height slightly above the first level windows
- windows of the first level are wood double-hung units, 1/1 lights, approximately four feet square

## Gaps

- Single front (north) photo; east/west/south fenestration from text (entrances, transom grouping, dormers, small square eave windows, fire chute) with classroom window counts inferred symmetrically.
- Footprint main block ~24.8x24.3 m exceeds text 23.0x23.6 m (eaves/tracing); model kept within footprint. Low south projection in footprint is not described in the nomination text or visible in the front photo: modeled low with inferred windows, flagged as undocumented/likely later addition.
- Text counts three stories including the below-grade first level; photo shows two full floors over a raised basement. Modeled as photographed.
- ML height 5.77 m rejected; eave 8.7 m / ridge 11.3 m / chimney 12.6 m inferred. Buff/dark-red colors from text; roof shingle color from B/W photo.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
