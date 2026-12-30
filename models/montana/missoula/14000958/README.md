---
nrhp_ref: '14000958'
nrhp_refs_all:
- '14000958'
name: Double Arrow Lodge
state: montana
county: Missoula
county_slug: missoula
city: Seeley Lake
address: 301 Lodge Way
gers_id: 36302336-6b7f-472b-935a-951957dd48a3
status: finished
publishable: true
held_reason: null
lon: -113.45762747692308
lat: 47.15156330000001
eave_height_m: 4.38
total_height_m: 9.18
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000958
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: ML polygon is rectilinear only in a frame rotated 26.5deg (long axis ENE-WSW, facade
    SSE vs nomination 'south'); decomposition into west wing / central N-S block / east wing / south addition
    follows polygon lobes, but internal wing split (u=11.4) is interpretation. South addition lobe 15.8x17.6m
    is very large for the described kitchen ell and may include porch/parking in ML outline.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/14000958.py
model_file: models/montana/missoula/models-by-gers/36302336-6b7f-472b-935a-951957dd48a3.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.45762747692308
  lat: 47.15156330000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d0000005d0652184a5d5cc0ed1ae3795f9347402f8e2507475d5cc06f4feb9161934740bd70e7c2485d5cc02577d8446693474030c50bd8445d5cc08f215bf168934740959ee925465d5cc04bdea5796c9347409fb6fc76485d5cc07c687ae46a934740c3ff0c25495d5cc0cebcc1bc6c93474015de8a694b5d5cc0cfc2f92f6b934740a43fea654a5d5cc006e22b7068934740d89fc4e74e5d5cc01a2b7b5c659347402640a8e64d5d5cc0f74663a362934740500d45cb4b5d5cc032cfa513649347405d0652184a5d5cc0ed1ae3795f934740
  bbox:
  - -113.457941
  - 47.1513512
  - -113.4573269
  - 47.1517559
  index_anchor_offset_m: 7.89
---

# 14000958 — Double Arrow Lodge

301 Lodge Way, Seeley Lake, Missoula County, Montana.

Status **finished**. GERS `36302336-6b7f-472b-935a-951957dd48a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000958.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- T-shaped Rustic-style building constructed in 1929-1930 from locally obtained materials
- north-south section and east wing of the building are 1½ stories
- lodge features intersecting gable roofs sheathed in metal
- central gable-front flanked by side-gable-roofed wings
- exterior rubblestone chimney is central to and visually dominates the gable
- east wing sports three gable roof dormers

## Footprint mismatch

ML polygon is rectilinear only in a frame rotated 26.5deg (long axis ENE-WSW, facade SSE vs nomination 'south'); decomposition into west wing / central N-S block / east wing / south addition follows polygon lobes, but internal wing split (u=11.4) is interpretation. South addition lobe 15.8x17.6m is very large for the described kitchen ell and may include porch/parking in ML outline.

## Gaps

- TEXT-ONLY: Photos PDF placeholder; no photos viewed, fenestration placement from S7 prose only
- No dimensions in nomination; heights from Overture 4.38m eave + manifest total 9.18m, wing ridges estimated
- Central block east face at u=11.4m and east-wing exposed facade length inferred from footprint decomposition
- West-wing south windows west of addition inferred (not described); Double Arrow brand in balcony railing omitted (blank panel)
- Metal roof color not stated; muted dark grey chosen. Dormer clapboard color not stated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
