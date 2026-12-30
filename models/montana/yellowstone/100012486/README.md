---
nrhp_ref: '100012486'
nrhp_refs_all:
- '100012486'
name: Carpenter Paper Company
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 2019 Montana Avenue
gers_id: 530074ee-1f7a-4927-a7e5-53bbe470e9fd
status: finished
publishable: true
held_reason: null
lon: -108.49631386666667
lat: 45.785756388888885
eave_height_m: 6.67
total_height_m: 9.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012486
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: footprint 41.3m facade x ~38m deep fits warehouse (16,760 sq ft floor);
    center parapet 8.6/step 9.05m, wings 5.0m by photo vs Overture ML 6.67m blend.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100012486.py
model_file: models/montana/yellowstone/models-by-gers/530074ee-1f7a-4927-a7e5-53bbe470e9fd.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.49631386666667
  lat: 45.785756388888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000c9714cbbbd1f5bc00926edfc91e44640deb87b6fc21f5bc0f24ef4af9be44640ea3587b5c21f5bc00430af6d9be446402a4def87c41f5bc05e0b1fb699e44640d4dd2ba9c91f5bc09cab41f394e44640ed6de987c71f5bc0d4a2998290e446406cddbc27c51f5bc0835ac2908be44640ddf4c2f8c41f5bc06b8ebd288be44640c9714cbbbd1f5bc00926edfc91e44640
  bbox:
  - -108.4966834
  - 45.7854968
  - -108.4959553
  - 45.7860012
  index_anchor_offset_m: 0.8
---

# 100012486 — Carpenter Paper Company

2019 Montana Avenue, Billings, Yellowstone County, Montana.

Status **finished**. GERS `530074ee-1f7a-4927-a7e5-53bbe470e9fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100012486.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- reinforced concrete and brick warehouse in 1917
- Western Commercial style building, which features multicolored brick, recessed brick panels, and diamond-shaped inlays on the vertical pilasters
- In 1922, WNU added an east-side addition
- In 1951, Carpenter added a thirty-five-thousand square-foot warehouse addition

## Footprint mismatch

Minor: footprint 41.3m facade x ~38m deep fits warehouse (16,760 sq ft floor); center parapet 8.6/step 9.05m, wings 5.0m by photo vs Overture ML 6.67m blend.

## Gaps

- NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG); sculpted from SHPO/Historic Montana nomination-derived text + front and SW-oblique photos viewed
- 1922 east addition vs 1951 addition wing attribution not resolved from photos; wings modeled as photographed
- NE/rear fenestration and rear overhead doors inferred warehouse-regular
- Rooftop terrace/rail visible in oblique photo not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
