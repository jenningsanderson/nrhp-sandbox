---
nrhp_ref: '77000820'
nrhp_refs_all:
- '77000820'
name: Sherman, Byron R., House
state: montana
county: Meagher
county_slug: meagher
city: White Sulphur Springs
address: 310 2nd Ave., NE
gers_id: 80e75ffd-27cb-4636-8678-c7ef012051fc
status: finished
publishable: true
held_reason: null
lon: -110.9008912
lat: 46.550869999999996
eave_height_m: 6.56
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000820.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000820.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000820
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/77000820.py
model_file: models/montana/meagher/models-by-gers/80e75ffd-27cb-4636-8678-c7ef012051fc.gltf
index: models/montana/meagher/index.yaml
anchor:
  lon: -110.9008912
  lat: 46.550869999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000e5b7e864a9b95bc0880e8123814647408dee2076a6b95bc0e816ba1281464740d5b48b69a6b95bc06859f78f854647402c7e5358a9b95bc00951bea085464740e5b7e864a9b95bc0880e812381464740
  bbox:
  - -110.900964
  - 46.550814
  - -110.900782
  - 46.550953
  index_anchor_offset_m: 2.04
---

# 77000820 — Sherman, Byron R., House

310 2nd Ave., NE, White Sulphur Springs, Meagher County, Montana.

Status **finished**. GERS `80e75ffd-27cb-4636-8678-c7ef012051fc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77000820.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story structure rests on an elevated basement
- heavily rusticated stone (the back, or east facade is layed up in field stone)
- With the exception of two full height towers along the south facade, the plan of the mansion is square, about 40 feet to the side
- porch inset into the northwest corner of the building, enclosed by one semi-circular arched opening on the north side and three identical openings along the west
- Below the porch are two semi-circular headed basement windows on the west side and one square-headed basement window on the north
- Centered above the porch on the west are two semi-circular headed windows, and between and above these, in the gable, is a small circular window

## Gaps

- ML footprint is a plain 13.9x15.4m rectangle: it does not resolve the SW 45-degree tower, circular south tower or inset NW porch. Towers/porch sculpted within footprint extents from text+photos; exact projection depths inferred, flagged.
- Photo-synthesis note claiming no conical/circular tower visible was from p.1 only; p.3 south view clearly shows both towers and conical roof - modeled as photographed on p.3.
- East (field-stone) facade not photographed; fenestration inferred from text rule (square-headed 2nd floor east). North/east small gables + north dormer from text, sized by photo proportion.
- ML height 6.56m rejected; eave 8.2m, hip 11.0m, SW gable 11.5m, conical apex 13.0m inferred. Granite grey-brown + dark shingle roof from B/W photos/text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
