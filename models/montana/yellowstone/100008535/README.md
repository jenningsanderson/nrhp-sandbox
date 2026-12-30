---
nrhp_ref: '100008535'
nrhp_refs_all:
- '100008535'
name: James F. Battin Federal Building (Courthouse & Federal Office Building)
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 316 North 26th St.
gers_id: 3b40bc70-1521-4836-9622-9dbc1d947583
status: finished
publishable: true
held_reason: null
lon: -108.5057041
lat: 45.78524716
eave_height_m: 19.86
total_height_m: 19.86
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008535.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008535.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008535
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Good fit: Overture/OSM rectangle 83.0x38.5m used as-is, 5 floors, height 19.86m
    kept (eave 19.0 + parapet/penthouse).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100008535.py
model_file: models/montana/yellowstone/models-by-gers/3b40bc70-1521-4836-9622-9dbc1d947583.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.5057041
  lat: 45.78524716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000005732b6c656205bc08a62a8797de44640287513c660205bc0f78ce9ae91e44640e33cf77967205bc0cbc4083c8be44640479a2e7a5d205bc05e9ac70677e446405732b6c656205bc08a62a8797de44640
  bbox:
  - -108.5063157
  - 45.7848824
  - -108.5052964
  - 45.7856959
  index_anchor_offset_m: 9.17
---

# 100008535 — James F. Battin Federal Building (Courthouse & Federal Office Building)

316 North 26th St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `3b40bc70-1521-4836-9622-9dbc1d947583`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008535.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- white chipped quartz pre-cast panels above a dark granite cladding giving it a floating appearance (City of Billings FY23 budget)
- Undulating entrance canopies present a contrast to the strict symmetry of the upper facades (City of Billings)
- 215,000 SF Stillwater Building - formerly the James F. Battin Federal Building - 1963 U.S. Federal Courthouse (JLG Architects)
- Photo: 5 stories, recessed dark-glass ground floor on columns, 4 upper floors of diamond folded panels with narrow vertical windows, flat roof

## Footprint mismatch

Good fit: Overture/OSM rectangle 83.0x38.5m used as-is, 5 floors, height 19.86m kept (eave 19.0 + parapet/penthouse).

## Gaps

- NPS Text and Photos PDFs both not digitized (1965-byte placeholder PNG); sculpted from 2025 Wikimedia south/east photo + City of Billings/JLG descriptions, NOT nomination Section 7
- North/west elevations and any additional entrance canopies inferred by symmetry; only south+east canopies modeled (photo)
- Later skybridge at east end omitted (not part of 1965 building)
- Folded precast diamond panels rendered as flat diamond insets, not true folded geometry; bay counts 30 long/14 short from photo count
- Penthouse size/position approximate, capped at Overture total height

## Judge / review summary

_No judge/review summary recorded in index.yaml._
