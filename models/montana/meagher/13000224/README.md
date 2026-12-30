---
nrhp_ref: '13000224'
nrhp_refs_all:
- '13000224'
name: Stockmen's Bank of Martinsdale
state: montana
county: Meagher
county_slug: meagher
city: Martinsdale
address: 9 Main St.
gers_id: 8b092cf6-3599-4402-885c-be4e18005821
status: finished
publishable: true
held_reason: null
lon: -110.31503273999999
lat: 46.45865818
eave_height_m: 5.0
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000224
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture footprint 17.7x8.4m vs nomination ~60x30ft (18.3x9.1m); used as-is,
    east short edge is Main St principal facade per text.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/13000224.py
model_file: models/montana/meagher/models-by-gers/8b092cf6-3599-4402-885c-be4e18005821.gltf
index: models/montana/meagher/index.yaml
anchor:
  lon: -110.31503273999999
  lat: 46.45865818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000092d6cee627945bc0e4e83b09b63a474001f6d1a92b945bc097d52ab0b63a4740553948e32b945bc062105839b43a4740b079b02028945bc0b0236992b33a474092d6cee627945bc0e4e83b09b63a4740
  bbox:
  - -110.3151787
  - 46.4586051
  - -110.3149354
  - 46.4587002
  index_anchor_offset_m: 1.97
---

# 13000224 — Stockmen's Bank of Martinsdale

9 Main St., Martinsdale, Meagher County, Montana.

Status **finished**. GERS `8b092cf6-3599-4402-885c-be4e18005821`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000224.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, brick and structural clay tile commercial building
- approximately 60' x 30' rectangular footprint, with the longer side running east-west along Grant Avenue
- roof slopes from the 16' tall east facade to the 12' tall rear elevation
- Simple, squared brick pilasters define the bays
- heavy cast concrete frieze and cornice embellished with evenly-spaced, simple block modillions
- 5' x 5' stationary pane and operational transom with three horizontally-arranged lights containing a spoke or "Union Jack" pattern

## Footprint mismatch

Minor: Overture footprint 17.7x8.4m vs nomination ~60x30ft (18.3x9.1m); used as-is, east short edge is Main St principal facade per text.

## Gaps

- TEXT ONLY: Photos PDF is NPS not-digitized placeholder (p.1 viewed); no photo-vs-render possible, render compared against nomination description only
- Brown tapestry brick (east/south) vs red brick (north/rear) not differentiated - single wall material
- STOCKMENS BANK lettering abstracted as 13 trim blocks on architrave, not letterforms
- Union Jack transom spokes abstracted as vertical bars; recessed-panel dentils simplified
- South parapet stepping inferred from roof slope; text specifies stepping only for north parapet
- c.1960 red garage/blue entrance paint not differentiated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
