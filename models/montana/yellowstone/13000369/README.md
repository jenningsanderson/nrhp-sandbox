---
nrhp_ref: '13000369'
nrhp_refs_all:
- '13000369'
name: Northern Hotel
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 19 N. Broadway
gers_id: 4263403d-ac8c-41ef-91b7-9047375b2e24
status: finished
publishable: true
held_reason: null
lon: -108.50517107142856
lat: 45.78213325714286
eave_height_m: 39.0
total_height_m: 39.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000369
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Overture footprint 45.6x40.0m in local axes vs nomination 133x133ft (40.5x40.5m)
    square: oversized ~5m in NW-SE axis; NW corner stepped notch 1.3x5.9m read as canted-entry recess.
    Model rooted to footprint outer planes, fenestration counts from text distributed over longer facade.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/13000369.py
model_file: models/montana/yellowstone/models-by-gers/4263403d-ac8c-41ef-91b7-9047375b2e24.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50517107142856
  lat: 45.78213325714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000001c203dea54205bc01943948a21e44640e9279cdd5a205bc0fe9dedd11be44640e620e86855205bc03923efc110e446401fdcf86e4e205bc02a8b677517e44640ed1406c053205bc0306bbd3a22e44640873254c554205bc05aa8eb3f21e446401c203dea54205bc01943948a21e44640
  bbox:
  - -108.505546
  - 45.7817614
  - -108.5047872
  - 45.7822946
  index_anchor_offset_m: 11.14
---

# 13000369 — Northern Hotel

19 N. Broadway, Billings, Yellowstone County, Montana.

Status **finished**. GERS `4263403d-ac8c-41ef-91b7-9047375b2e24`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000369.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- ten-story Northern Hotel fronts on North Broadway to the west and First Avenue North to the north
- two-story base surmounted by an L-shaped eight-story tower rising from the northwest corner
- situated with 133 feet along North Broadway and 133 feet along First Avenue North
- approximately 129 feet in height, including the two mechanical penthouses
- corner has canted entry that holds an aluminum frame glass door
- new 40' blade LED sign that reads NORTHERN HOTEL

## Footprint mismatch

Overture footprint 45.6x40.0m in local axes vs nomination 133x133ft (40.5x40.5m) square: oversized ~5m in NW-SE axis; NW corner stepped notch 1.3x5.9m read as canted-entry recess. Model rooted to footprint outer planes, fenestration counts from text distributed over longer facade.

## Gaps

- Photos PDF is NPS not-digitized placeholder (1 page viewed); sculpted from Section 7 text only, no photo comparison possible.
- L-wing depth (~14m), penthouse sizes/positions, storefront spacing on First Ave (text counts overlap), and floor heights inferred; total 39.3m from text ~129ft incl penthouses, eave 35.6m allocated.
- Rainbow granite, blond brick and limestone all share the single trim material; NORTHERN penthouse letters and blade-sign lettering represented as bands/stripes, no text geometry.
- East alley centre back-of-house section simplified; interior, glass-block transom detail and ladder detail omitted/simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
