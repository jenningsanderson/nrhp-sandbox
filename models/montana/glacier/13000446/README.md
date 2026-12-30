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
lon: -112.32644675925927
lat: 48.63219793333333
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
anchor:
  lon: -112.32644675925927
  lat: 48.63219793333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001b00000045e4aa68e2145cc0d6011077f55048406e01fcaee3145cc0bd8bf7e3f6504840b90265aee7145cc07fb4498ff0504840673bf07be5145cc0c83e6df9ed504840121db8b9e7145cc041dd9b3aea504840ee6eaf16e9145cc041dd9b3aea50484095545c0be9145cc0de57e542e5504840178c005dea145cc04e69b3a0e6504840cfd66608ec145cc03819b03fe4504840a1bdfa78e8145cc05e2f4d11e0504840012b2c5de6145cc0ebf76981e2504840f5c18defe6145cc0682dbb16e35048406e01fcaee3145cc08c7967fee25048406e01fcaee3145cc03819b03fe4504840dabd26b5e1145cc05426eb26e7504840d311c0cde2145cc0cbe08332e8504840c7a82160e3145cc058a9a0a2ea504840af63b72ae4145cc08841aa72eb50484092af0452e2145cc063a70ea8ed50484015747b49e3145cc0272d019dee50484092af0452e2145cc0501c40bfef504840995b6b39e1145cc0923f1878ee504840e19dd733df145cc05bd82ec8f15048406fb1474de0145cc02ac423f1f2504840f3a908dcdf145cc01ea0a0b9f35048405d9c42f8e1145cc05237610cf650484045e4aa68e2145cc0d6011077f5504840
  bbox:
  - -112.3269063
  - 48.631838
  - -112.3261232
  - 48.6325345
  index_anchor_offset_m: 2.66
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
