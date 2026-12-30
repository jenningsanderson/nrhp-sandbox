---
nrhp_ref: '88001120'
nrhp_refs_all:
- '88001120'
name: St. Benedict's Catholic School
state: montana
county: Musselshell
county_slug: musselshell
city: Roundup
address: 524 First St., W
gers_id: 4fa346df-811b-4ed0-a1ef-d4f2281252cd
status: finished
publishable: true
held_reason: null
lon: -108.54304457777778
lat: 46.44659563333333
eave_height_m: 5.29
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001120
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint east protrusion (x3.5..7.2, y-9.2..9.0) is the noncontributing board-and-batten
    shed merged into the OSM polygon; modeled low (2.9m) and labeled, main block is x-6.7..3.5 x y-11.4..11.4.
    Central bay: text says recessed slightly, photos show it projecting slightly with raised parapet --
    photo followed. Overture ML height 5.29m rejected (parapet 10.0m from 9ft basement + 12ft ceilings
    + p…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001120.py
model_file: models/montana/musselshell/models-by-gers/4fa346df-811b-4ed0-a1ef-d4f2281252cd.gltf
index: models/montana/musselshell/index.yaml
anchor:
  lon: -108.54304457777778
  lat: 46.44659563333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000dfbeb3e2c0225bc06c02b1112d3947408aa07b20c3225bc06c02b1112d39474031862815c3225bc0759549682639474020ae4104c1225bc07b6c263a2639474091f359f9c0225bc0815770e4263947401b7edc23c0225bc0754d92f8263947401b7edc23c0225bc0d75c7f5c2c39474038d906eec0225bc0ef9e4d582c394740dfbeb3e2c0225bc06c02b1112d394740
  bbox:
  - -108.5431596
  - 46.4464791
  - -108.5429773
  - 46.4466879
  index_anchor_offset_m: 2.21
---

# 88001120 — St. Benedict's Catholic School

524 First St., W, Roundup, Musselshell County, Montana.

Status **finished**. GERS `4fa346df-811b-4ed0-a1ef-d4f2281252cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001120.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, buff-colored brick building with a full daylight basement
- facade is symmetrically organized and consists of three bays, with the central bay recessed slightly
- concrete belt course runs at the first floor window sill level
- belt course at the second floor lintel level serves to define the parapet
- one large chimney, set off-center on the flat roof
- Crosses set in the brick above the main and side entries

## Footprint mismatch

Footprint east protrusion (x3.5..7.2, y-9.2..9.0) is the noncontributing board-and-batten shed merged into the OSM polygon; modeled low (2.9m) and labeled, main block is x-6.7..3.5 x y-11.4..11.4. Central bay: text says recessed slightly, photos show it projecting slightly with raised parapet -- photo followed. Overture ML height 5.29m rejected (parapet 10.0m from 9ft basement + 12ft ceilings + photo proportion).

## Gaps

- North side-entry placement uncertain: text places it on north elevation, but photo p.7 north end reads as 4 plain windows and p.5 is ambiguous; modeled at west end of north wall per text, flagged.
- Name panel modeled as plain trim panel (lettering not modeled).
- Interior-boarded windows not shown; exterior sash modeled as in photos.
- Shed siding texture is plain dark material, not board-and-batten geometry.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
