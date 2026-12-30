---
nrhp_ref: '90000646'
nrhp_refs_all:
- '90000646'
name: Hammond Arcade
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 101 S. Higgins Ave.
gers_id: 4cf85307-0b21-49ee-83a7-12d1b1944590
status: finished
publishable: true
held_reason: null
lon: -113.9958770875
lat: 46.869866737500004
eave_height_m: 9.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000646
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint polygon (irregular, ~49m east frontage x ~25m north frontage, SW notch)
    used as-is and matches text ''irregular shaped''; SW notch interpreted as arcade/neighbour indentation.
    HEIGHT FLAG: manifest eave 9.0m is class-default (no Overture height) and incompatible with one-story
    photos; parapet 6.8m, battlements 7.9m (8.0m with cap) by photo proportion, awning at ~3.4m dividing
    upper/lower…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000646.py
model_file: models/montana/missoula/models-by-gers/4cf85307-0b21-49ee-83a7-12d1b1944590.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9958770875
  lat: 46.869866737500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000800000075875e90be7f5cc0f9ed354e546f474077c7180eba7f5cc0b93e62aa4f6f4740a95ac125b67f5cc018ba6d3a5d6f474041f6d5b0ba7f5cc08d3a843b616f4740c2c5e5d3be7f5cc0cc8af216596f47405d2beb48bf7f5cc0807d1931586f47407b33c577bd7f5cc0b0abc953566f474075875e90be7f5cc0f9ed354e546f4740
  bbox:
  - -113.9960501
  - 46.8696187
  - -113.9954924
  - 46.8701548
  index_anchor_offset_m: 6.21
---

# 90000646 — Hammond Arcade

101 S. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `4cf85307-0b21-49ee-83a7-12d1b1944590`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000646.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, irregular shaped, Art Deco style brick commercial building with five front bays and five north-side bays
- demarcated by stepped polychrome brick battlements
- located at the southeast corner of Higgins Avenue and Front Street
- flat header cornice interrupted by battlements (six on the north side of the building and nine on the east side of the building)
- Brick veneered concrete pilasters divide bays
- Ceramic tile ... at about the 6 1/2-foot level of the pilasters

## Footprint mismatch

Footprint polygon (irregular, ~49m east frontage x ~25m north frontage, SW notch) used as-is and matches text 'irregular shaped'; SW notch interpreted as arcade/neighbour indentation. HEIGHT FLAG: manifest eave 9.0m is class-default (no Overture height) and incompatible with one-story photos; parapet 6.8m, battlements 7.9m (8.0m with cap) by photo proportion, awning at ~3.4m dividing upper/lower halves per text.

## Gaps

- Polychrome brick (red/green/brown/caramel/cream) approximated with wall+cream trim materials; individual colored brick pattern not modeled.
- Storefront tenant divisions/signage not modeled (no lettering); NE corner remodeled tile apron simplified to standard apron.
- Interior arcade/skylights: skylight boxes only, interior not modeled.
- Rear slope: two rear floors shown on flat ground plane; actual grade drop not modeled.
- Parapet/battlement heights by photo proportion; no dimensions in text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
