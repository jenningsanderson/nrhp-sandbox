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
lon: -108.4963196
lat: 45.7857504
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
