---
nrhp_ref: '100006231'
nrhp_refs_all:
- '100006231'
name: Paradise School
state: montana
county: Sanders
county_slug: sanders
city: Paradise
address: 2 Schoolhouse Hill Rd.
gers_id: 1972054f-5a7d-43b1-83cb-4bd93ca55ba4
status: finished
publishable: true
held_reason: null
lon: -114.7959136
lat: 47.3874599
eave_height_m: 6.5
total_height_m: 13.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006231
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: OSM footprint (44.3x44.5m bbox, 20 pts) merges the 1910 school SW block
    (~16.4x16.0m) with a later gym/cafeteria NE block and connecting corridor. Model is the school only
    on the SW block, front on its SE edge; most of the footprint polygon (gym) is intentionally empty.
    Central bay projection (1.05m) is not in the OSM outline.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100006231.py
model_file: models/montana/sanders/models-by-gers/1972054f-5a7d-43b1-83cb-4bd93ca55ba4.gltf
index: models/montana/sanders/index.yaml
---

# 100006231 — Paradise School

2 Schoolhouse Hill Rd., Paradise, Sanders County, Montana.

Status **finished**. GERS `1972054f-5a7d-43b1-83cb-4bd93ca55ba4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006231.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- elegant, four-room, brick school with Italian Renaissance and Craftsman style details (Historic Montana)
- projecting central entrance with the arched window providing light to the hallways and staircases (Montana's Historic Landscapes)
- From its opening in 1910 (Historic Montana)
- designed this elegant, four-room, brick school (Historic Montana)

## Footprint mismatch

MAJOR: OSM footprint (44.3x44.5m bbox, 20 pts) merges the 1910 school SW block (~16.4x16.0m) with a later gym/cafeteria NE block and connecting corridor. Model is the school only on the SW block, front on its SE edge; most of the footprint polygon (gym) is intentionally empty. Central bay projection (1.05m) is not in the OSM outline.

## Gaps

- NPS NOT DIGITIZED: Text and Photos PDFs both returned 1,965-byte 'Unknown Asset' placeholder PNG (listed 2021); sculpted from Historic Montana (MT SHPO sign program) text + 2 photos viewed, not nomination Section 7/photos
- MAJOR footprint mismatch: OSM polygon merges 1910 school (SW block) with later gym/cafeteria (NE block) + corridor; only school modeled, gym/cafeteria omitted
- Heights estimated from photo proportion (eave 8.3m, ridge 10.15m, cupola 13.25m); manifest area-default 6.5m rejected as too low for 2 tall stories + cupola
- SW side and rear fenestration inferred (no photos); ramp railing and PARADISE ELEMENTARY lettering omitted; cupola drum is cream trim material, whiter in photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
