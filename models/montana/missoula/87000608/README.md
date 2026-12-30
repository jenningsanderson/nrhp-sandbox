---
nrhp_ref: '87000608'
nrhp_refs_all:
- '87000608'
name: Knowles Building
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 200--210 S. Third St. W
gers_id: 8012a548-711b-42e5-b324-cde3d0b3ebaf
status: finished
publishable: true
held_reason: null
lon: -113.99925759166666
lat: 46.86722
eave_height_m: 6.07
total_height_m: 8.66
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000608
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Partial: main pair + east addition fit southern polygon; northern protrusion (x[-4.6,5.5]
    to y18.7) is the post-1929 multi-bay wooden garage perpendicular to rear wall - excluded as later/non-contributing,
    leaving that footprint portion empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87000608.py
model_file: models/montana/missoula/models-by-gers/8012a548-711b-42e5-b324-cde3d0b3ebaf.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99925759166666
  lat: 46.86722
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000c00000010ccd1e3f77f5cc0a5660fb4026f4740e04735ecf77f5cc07fa31d37fc6e474031cf4a5af17f5cc0deab5626fc6e474049111956f17f5cc0433d7d04fe6e4740d2e0b6b6f07f5cc0433d7d04fe6e4740ccc4beaef07f5cc0f9f4d896016f4740026553aef07f5cc07cd3f4d9016f474006d49b51f37f5cc04c4f58e2016f47401e166a4df37f5cc0d482177d056f4740d6011077f57f5cc0d482177d056f4740bebf417bf57f5cc0d5eaabab026f474010ccd1e3f77f5cc0a5660fb4026f4740
  bbox:
  - -113.999507
  - 46.86707
  - -113.999065
  - 46.867355
  index_anchor_offset_m: 4.77
---

# 87000608 — Knowles Building

200--210 S. Third St. W, Missoula, Missoula County, Montana.

Status **finished**. GERS `8012a548-711b-42e5-b324-cde3d0b3ebaf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000608.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- pair of two story, masonry buildings, separated by a masonry party wall
- decorative corbeling at the cornice line, which is capped by a sandstone coping
- entrances to the upper floors project slightly from the wall surface and break the cornice line
- Romanesque arched windows framed with hood molds
- plate glass commercial glazing, and amethyst glass transoms
- Oriel windows serve as the major decorative features on both the front and rear elevations

## Footprint mismatch

Partial: main pair + east addition fit southern polygon; northern protrusion (x[-4.6,5.5] to y18.7) is the post-1929 multi-bay wooden garage perpendicular to rear wall - excluded as later/non-contributing, leaving that footprint portion empty.

## Gaps

- Northern footprint protrusion is post-1929 rear wooden garage - not modeled (see mismatch).
- Parapet 7.9/entrance piers 8.66m by photo proportion; Overture ML height 6.07m rejected (storefront + apartment floor + cornice cannot fit).
- West building darker brick in photos; single wall material used, tone difference not modeled. Awnings are photo-era, not in text - included as photo evidence.
- Rear window/door counts partly inferred where trees/garage obscure rear photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
