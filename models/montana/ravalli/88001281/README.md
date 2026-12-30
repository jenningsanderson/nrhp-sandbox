---
nrhp_ref: '88001281'
nrhp_refs_all:
- '88001281'
name: Ellis, E. G., House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 801 N. Third
gers_id: 37826a25-6ca8-45c8-92e7-1a06820ba26f
status: finished
publishable: true
held_reason: null
lon: -114.15989565714287
lat: 46.2545861
eave_height_m: 5.7
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001281
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001281.py
model_file: models/montana/ravalli/models-by-gers/37826a25-6ca8-45c8-92e7-1a06820ba26f.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.15989565714287
  lat: 46.2545861
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000004d4233993b8a5cc06bbf10cd9720474082806bdd3c8a5cc02fd571a1972047409a6615913c8a5cc05bf0fd689320474012a04bdd3a8a5cc0a3128da493204740faa298173b8a5cc0fa3779db962047404d2b2a873b8a5cc083bf5fcc962047404d4233993b8a5cc06bbf10cd97204740
  bbox:
  - -114.1599649
  - 46.2544986
  - -114.1598428
  - 46.2546326
  index_anchor_offset_m: 3.59
---

# 88001281 — Ellis, E. G., House

801 N. Third, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `37826a25-6ca8-45c8-92e7-1a06820ba26f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001281.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- tall, vertical proportion, two-story, wood frame resience on a rubble stone foundation with a concrete plaster coat over the stone
- a full wrap around porch to the front, addressing Adirondac, with two wooden riser front steps
- front porch is supported by turned solid wood columns with small scroll brackets and a fancy cut spindle railing
- A vertical slat board skirting is below the front porch
- The one addressing Adirondac has a small gable over the front steps
- Siding is narrow beveled siding with vertical corner trim

## Gaps

- FOOTPRINT FLAG: wrap porch projects east/north-east beyond the OSM footprint (its NE notch is the porch zone) as photographed p.1; contributing rear garage is a separate building and is not modeled.
- South 1-story addition split (v<-3.2) inferred: footprint has no break; slider windows from text, unseen in photo.
- West/south fenestration inferred from text window type; only east/north elevations photographed. Siding color light gray-white from B/W photo tone, exact color unknown.
- Turned columns/scroll brackets/spindle railing simplified to posts+rails+balusters.
- ORIENTATION FLAG: photo p.1 caption 'East elevation' composition (chimney bay left, porch right) does not reconcile with footprint+text cardinals (bay north, porch east) from a NE camera; modeled per footprint+text, exact photo viewpoint not reproduced.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
