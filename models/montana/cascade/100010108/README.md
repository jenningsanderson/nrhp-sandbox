---
nrhp_ref: '100010108'
nrhp_refs_all:
- '100010108'
name: Baatz Block
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 400-402 2nd Avenue South
gers_id: b9ed7183-14e2-42c7-99df-8b5113c7d347
status: finished
publishable: true
held_reason: null
lon: -111.30002743636364
lat: 47.502814309090915
eave_height_m: 8.12
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010108
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint ~66x45m polygon with east appendage (merged whole block/neighbours)
    vs ~21m photo facade. Modeled 21x18m at NE of main rectangle on north/2nd Ave S frontage; remainder
    of polygon left empty. Facade orientation/placement inferred from address+corner photos.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100010108.py
model_file: models/montana/cascade/models-by-gers/b9ed7183-14e2-42c7-99df-8b5113c7d347.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.30002743636364
  lat: 47.502814309090915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b0000009a04148f30d35bc0aaaf535161c04740b61ac8693ed35bc0282d5c5661c0474075594c6c3ed35bc0881ee7ec53c0474057aa550534d35bc034208ce953c04740f78a130434d35bc079fc28345ac04740d51cc5de30d35bc0e43c52335ac047400bbd59de30d35bc0dde9735a5cc047402ff598ed2fd35bc0dde9735a5cc0474065952ded2fd35bc04738d2be5ec0474064647f8f30d35bc04738d2be5ec047409a04148f30d35bc0aaaf535161c04740
  bbox:
  - -111.300685
  - 47.5025608
  - -111.2998002
  - 47.5029705
  index_anchor_offset_m: 18.6
---

# 100010108 — Baatz Block

400-402 2nd Avenue South, Great Falls, Cascade County, Montana.

Status **finished**. GERS `b9ed7183-14e2-42c7-99df-8b5113c7d347`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010108.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story Baatz Block housed a former tavern/cabaret, hotel and apartments. Built in 1913
- restored or preserved original features such as the skylight above the main stairwell, pressed tin ceilings, historic wood windows, the original storefront, prismatic glass windows
- Built in 1913 as a 40-room hotel
- dark red brick with lighter tan brick accents, decorative brickwork patterns below the roofline, and rows of white-framed windows - arched on the third floor and rectangular on the second (photo description, verified visually)

## Footprint mismatch

MAJOR: Overture footprint ~66x45m polygon with east appendage (merged whole block/neighbours) vs ~21m photo facade. Modeled 21x18m at NE of main rectangle on north/2nd Ave S frontage; remainder of polygon left empty. Facade orientation/placement inferred from address+corner photos.

## Gaps

- NO NOMINATION TEXT/PHOTOS: NPS pdfhost Text and Photos both return 'Unknown Asset' placeholder for this 2024 listing (fetched sequentially, viewed). Model from exterior photos + published descriptions only; Section 7 not read because unavailable.
- FOOTPRINT MAJOR mismatch (see footprintMismatch); placement/orientation within merged polygon inferred.
- Height inferred 11.2m parapet; Overture ML 8.12m rejected.
- East/south/rear fenestration inferred from side-photo descriptions; ground storefront layout partly obscured by renovation hoarding in photo.
- Parapet lettering suggested with blocks, not literal text geometry.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
