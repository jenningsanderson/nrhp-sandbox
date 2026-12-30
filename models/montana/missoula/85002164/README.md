---
nrhp_ref: '85002164'
nrhp_refs_all:
- '85002164'
name: Herzog, J. M., House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 1210 Toole Ave.
gers_id: 9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10
status: finished
publishable: true
held_reason: null
lon: -114.00828066363637
lat: 46.87829674545455
eave_height_m: 5.34
total_height_m: 11.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002164
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM footprint 10.9x19.0m irregular used as envelope including SE porch (south/east
    edges), north wing and rear-addition protrusion; main walls inset for porch/turret, turret centre
    at footprint SE corner area. Height mismatch: Overture ML 5.34m rejected as eave.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85002164.py
model_file: models/montana/missoula/models-by-gers/9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.00828066363637
  lat: 46.87829674545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000fc82273e88805cc04b68dce56c70474025d126e288805cc075e789e76c704740016e71e888805cc03694da8b687047400e982c9386805cc08f97248568704740f139668f86805cc09a0b5c1e6b7047401a434afd86805cc02ecb321f6b7047405c04c6fa86805cc0519bddff6c704740de10f46187805cc0e65ab4006d704740b591466087805cc039c9a0246e70474008a40e3c88805cc0f70725276e704740fc82273e88805cc04b68dce56c704740
  bbox:
  - -114.0083562
  - 46.8781897
  - -114.0082129
  - 46.8783616
  index_anchor_offset_m: 1.24
---

# 85002164 — Herzog, J. M., House

1210 Toole Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `9ae0527f-1ac1-44a1-b1eb-8b1d72cb1e10`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85002164.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- irregular plan of the two story Herzog House
- octagonal corner turret with bell-shaped roof and decorative finial
- intersecting projecting gables with returned eaves under the hip roof
- two, first floor bay windows
- entire structure is sheathed with bevel siding and has corner boards
- imbrication in the gable ends

## Footprint mismatch

Minor: OSM footprint 10.9x19.0m irregular used as envelope including SE porch (south/east edges), north wing and rear-addition protrusion; main walls inset for porch/turret, turret centre at footprint SE corner area. Height mismatch: Overture ML 5.34m rejected as eave.

## Gaps

- North/west window counts inferred; west oriel form from text + photo p.7 distance view.
- Rear hip addition window placement inferred from footprint protrusion + photo p.7.
- Heights by photo proportion eave 6.2m ridge 9.3m finial 11.65m; Overture ML 5.34m is roof-mean, not eave, not used.
- One-bay carport north of house not modeled (not part of house model).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
