---
nrhp_ref: '13000446'
nrhp_refs_all:
- '13000446'
name: Glacier County Courthouse
state: montana
county: Glacier
county_slug: glacier
city: Cut Bank
address: 512 E. Main St.
gers_id: 027eb113-bf9b-4461-871d-c8b9026bde46
status: finished
publishable: true
held_reason: null
lon: -112.3264642
lat: 48.632219
eave_height_m: 6.5
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000446
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: OSM footprint 57.6x77.0m merges historic courthouse + 2009 detention addition
    + 2011 sheriff''s office into one diagonal blob. Historic T rooted on 27.9m NW facade edge with stem
    inward; detention simplified SW/S; far SW lobe and east sheriff lobe of polygon not fully modeled
    / left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/13000446.py
model_file: models/montana/glacier/models-by-gers/027eb113-bf9b-4461-871d-c8b9026bde46.gltf
index: models/montana/glacier/index.yaml
---

# 13000446 — Glacier County Courthouse

512 E. Main St., Cut Bank, Glacier County, Montana.

Status **finished**. GERS `027eb113-bf9b-4461-871d-c8b9026bde46`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000446.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story, "T"-shaped, flat roofed, tan brick building
- raised three-story, central entry bay
- recessed two-story entry surrounded by champhered terra cotta panels
- stylized terracotta eagle relief, wings outstretched
- cast iron numbers read "1938"
- narrow, fluted, terra cotta-paneled recess runs from the steps to the roofline

## Footprint mismatch

MAJOR: OSM footprint 57.6x77.0m merges historic courthouse + 2009 detention addition + 2011 sheriff's office into one diagonal blob. Historic T rooted on 27.9m NW facade edge with stem inward; detention simplified SW/S; far SW lobe and east sheriff lobe of polygon not fully modeled / left empty.

## Gaps

- Photos PDF is NPS not-digitized placeholder; photos viewed embedded in Text PDF pp.40-48.
- Detention addition modeled as simplified low masses, not its full irregular bay-by-bay form; sheriff's office (separate noncontributing building) not modeled.
- Inscription/eagle/1938 rendered as geometry blocks/polygon, no text.
- Heights by photo proportion; Overture area-default 6.5m rejected for daylight basement + 2 stories + half-story central bay.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
