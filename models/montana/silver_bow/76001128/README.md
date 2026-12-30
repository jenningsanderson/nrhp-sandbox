---
nrhp_ref: '76001128'
nrhp_refs_all:
- '76001128'
name: Clark, Charles W., Mansion
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 108 N. Washington St.
gers_id: 4eb84101-69b1-4c5e-97a8-6c5f7860cb28
status: finished
publishable: true
held_reason: null
lon: -112.54166774000001
lat: 46.01346424
eave_height_m: 8.13
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001128
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: Overture/OSM footprint is a 26.6x20.6m rectangle (~545 m2), more than double the
    nomination's ~2600 sq ft (241 m2) floors and far wider than photo proportions; it appears merged with/expanded
    over the adjacent building east. Sculpted evidence form (main 12.5x20m + SW tower + west bay) anchored
    on the SW street corner (west/south footprint edges); east portion of polygon left empty.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/76001128.py
model_file: models/montana/silver_bow/models-by-gers/4eb84101-69b1-4c5e-97a8-6c5f7860cb28.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.54166774000001
  lat: 46.01346424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000b0becb56a8225cc031f614efb60147408ca03193a8225cc0d5acd804bd014740cb918433ae225cc0aba3f496bc014740b90f8af7ad225cc008ed3081b6014740b0becb56a8225cc031f614efb6014740
  bbox:
  - -112.5418824
  - 46.0133821
  - -112.5415246
  - 46.0135809
  index_anchor_offset_m: 3.36
---

# 76001128 — Clark, Charles W., Mansion

108 N. Washington St., Butte, Silver Bow County, Montana.

Status **finished**. GERS `4eb84101-69b1-4c5e-97a8-6c5f7860cb28`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001128.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large two and one half story mansion on an elevated basement
- large circular tower at the southwest corner and a three-sided full-height bay at the north end of the west facade
- Both of these elements are three and one half stories on an elevated basement, the tower topped by a steep conical roof and the bay topped by a steep octagonal roof
- brick bearing walls in checkerboard and other patterns of light and dark red brick
- cut gray limestone window enframements, surrounds, and string courses, including a course in a battlement motif
- A hip roof covers the main mass of the mansion, pierced by dormers

## Footprint mismatch

Overture/OSM footprint is a 26.6x20.6m rectangle (~545 m2), more than double the nomination's ~2600 sq ft (241 m2) floors and far wider than photo proportions; it appears merged with/expanded over the adjacent building east. Sculpted evidence form (main 12.5x20m + SW tower + west bay) anchored on the SW street corner (west/south footprint edges); east portion of polygon left empty.

## Gaps

- Footprint merged/oversized eastward (see footprintMismatch); east elevation inferred, garage NW not modeled (not in footprint).
- Checkerboard brick/diamond band approximated with material bands, no photo textures; stained glass as dark accent glass.
- Heights inferred from stories/photo; Overture 8.13m not total height.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
