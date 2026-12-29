---
nrhp_ref: '95001062'
nrhp_refs_all:
- '95001062'
name: Farmers and Merchants State Bank
state: montana
county: Lincoln
county_slug: lincoln
city: Eureka
address: 223 Dewey Ave.
gers_id: 8a4f6778-d6f0-4d69-948b-69e9fba62f4c
status: finished
publishable: true
held_reason: null
lon: -115.0535738
lat: 48.8805875
eave_height_m: 5.69
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001062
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
source_script: pipeline/manual/95001062.py
model_file: models/montana/lincoln/models-by-gers/8a4f6778-d6f0-4d69-948b-69e9fba62f4c.gltf
index: models/montana/lincoln/index.yaml
---

# 95001062 — Farmers and Merchants State Bank

223 Dewey Ave., Eureka, Lincoln County, Montana.

Status **finished**. GERS `8a4f6778-d6f0-4d69-948b-69e9fba62f4c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001062.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story brick structure with step-parapet roof
- constructed of common bond red brick in Western Commercial style
- large, round-arched brick openings across the first floor
- a course of brick dentils which visually separates upper and lower stories
- brick pilasters enframing the upper and side facades
- symmetrically organized around a central storefront spanned by a wide central arch, with two narrow flanking arches which frame doorways

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM L-polygon merges the bank (north strip 15.6m deep x 7.35m front) with the abutting single-story commercial building to the south (18x11.3m); only the bank is sculpted, southern footprint area left empty.
- Heights by photo proportion against 7.35m front: dentil course 3.7m, parapet 8.5m front stepping to 7.7m rear; Overture ML height 5.69m rejected (below two stories + parapet).
- Inset cornice panels modeled blank (no '19 BANK 07' letter geometry); stained-glass diamonds are trim material, colors not modeled.
- West porch stair/vestibule placement from text + p.7 is approximate; south casement position approximate.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
