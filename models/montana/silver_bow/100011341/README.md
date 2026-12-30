---
nrhp_ref: '100011341'
nrhp_refs_all:
- '100011341'
name: Castle Rock Lodge
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 665 Little Basin Creek Rd
gers_id: 1397a7cc-6655-4238-8bec-91282bc26460
status: finished
publishable: true
held_reason: null
lon: -112.5793592
lat: 45.8953968
eave_height_m: 7.5
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011341
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture ML footprint is only 8.3x7.1m near-square, too small/square for
    the gathering-room lodge (photo front ~2x depth); evidence form 15x8.5m modeled centered on footprint
    at its NE orientation, extending beyond polygon. Eave 5.4/ridge 8.4m vs Overture ML total 8.88m.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100011341.py
model_file: models/montana/silver_bow/models-by-gers/1397a7cc-6655-4238-8bec-91282bc26460.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.5793592
  lat: 45.8953968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000499c155113255cc05d19541b9cf246403140a20914255cc0f12e17f19df2464072fbe59315255cc0d449b6ba9cf246408a5759db14255cc010b056ed9af24640499c155113255cc05d19541b9cf24640
  bbox:
  - -112.579442
  - 45.895353
  - -112.579304
  - 45.895445
  index_anchor_offset_m: 1.08
---

# 100011341 — Castle Rock Lodge

665 Little Basin Creek Rd, Butte, Silver Bow County, Montana.

Status **finished**. GERS `1397a7cc-6655-4238-8bec-91282bc26460`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011341.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Built in 1928, the lodge exhibits several key traits of vernacular rustic architecture, including exposed rafter tails, horizontal peeled logs, and a granite cobble foundation
- open gathering room with exposed rafters and trusses
- two split-log staircases access an upper loft

## Footprint mismatch

MAJOR: Overture ML footprint is only 8.3x7.1m near-square, too small/square for the gathering-room lodge (photo front ~2x depth); evidence form 15x8.5m modeled centered on footprint at its NE orientation, extending beyond polygon. Eave 5.4/ridge 8.4m vs Overture ML total 8.88m.

## Gaps

- NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG); sculpted from SHPO listing summary + GSMW lodge photo viewed
- Lodge dimensions estimated from photo (15x8.5m); no nomination dimensions available
- Rear/NE fenestration inferred; only front+SW side photographed
- Camp cabins/other camp buildings not modeled - lodge only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
