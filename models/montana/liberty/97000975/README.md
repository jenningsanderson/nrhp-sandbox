---
nrhp_ref: '97000975'
nrhp_refs_all:
- '97000975'
name: First State Bank of Chester
state: montana
county: Liberty
county_slug: liberty
city: Chester
address: Jct. of Washington Ave. and First St. E
gers_id: 71094751-0a3b-471a-909a-260090936421
status: finished
publishable: true
held_reason: null
lon: -110.96485574
lat: 48.51305134
eave_height_m: 5.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000975.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000975.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000975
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
source_script: pipeline/manual/97000975.py
model_file: models/montana/liberty/models-by-gers/71094751-0a3b-471a-909a-260090936421.gltf
index: models/montana/liberty/index.yaml
anchor:
  lon: -110.96485574
  lat: 48.51305134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000009ff29eb9bdbd5bc0544db5bbac41484042ee7d05c4bd5bc0f55e2118ac41484054fd4ae7c3bd5bc01422e010aa414840b1016c9bbdbd5bc0731074b4aa4148409ff29eb9bdbd5bc0544db5bbac414840
  bbox:
  - -110.9650892
  - 48.5130025
  - -110.9646977
  - 48.5130839
  index_anchor_offset_m: 2.93
---

# 97000975 — First State Bank of Chester

Jct. of Washington Ave. and First St. E, Chester, Liberty County, Montana.

Status **finished**. GERS `71094751-0a3b-471a-909a-260090936421`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000975.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, rectangular brick building measures 30 feet by 60 feet
- red brick walls are juxtaposed against two sandstone belt courses
- dentiled concrete cornice is topped by a brick parapet
- second floor is divided into bays by brick pilasters
- entrance to the bank is diagonally set at the northeast corner. Ionic columns of sandstone support extended swan's neck brackets
- prominent second story turret originally projected over the entry... It was removed in the 1950s

## Gaps

- FOOTPRINT CONFLICT: Overture polygon 28.4x6.9m contradicts NRHP 60x30ft (18.3x9.1m) and 5-bay photo; massing uses NRHP dimensions oriented along footprint axis, centered on footprint centroid. Coordinator to review match/footprint.
- Text compass labels (north/west facades) contradict photo captions (north long, east short, NE entry); captions followed.
- Height photo-ratio estimate; south upper windows inferred (south photo shows plain wall).
- Fire stair simplified to landing + treads; swan's-neck brackets simplified to entablature slab; turret removed 1950s correctly absent.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
