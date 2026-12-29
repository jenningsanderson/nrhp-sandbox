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
lon: -113.4577281
lat: 47.1515447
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
