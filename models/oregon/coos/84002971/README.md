---
nrhp_ref: '84002971'
nrhp_refs_all:
- '84002971'
name: Marshfield Hotel
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 275 Broadway
gers_id: 0a670d11-87b2-4049-a821-fc7731831a1f
status: finished
publishable: true
held_reason: null
lon: -124.21339488571428
lat: 43.36907297142857
eave_height_m: 27.0
total_height_m: 28.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002971.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002971.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002971
  review: pipeline/manual-review/84002971-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: REAR-WING STEPPING: uniform 27m extrusion split into
    9-storey tower (west strip) + 3-storey wing (SE block, 11.4m) per Sec7 central tower/3-storey rear
    wing; front corrected to east facade (faces east, 7 bays), monitor centred on tower, azimuth to east
    front'
sculpt: sculpt.py
source_script: pipeline/manual/84002971.py
model_file: models/oregon/coos/models-by-gers/0a670d11-87b2-4049-a821-fc7731831a1f.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21339488571428
  lat: 43.36907297142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000bc838e0ca80d5fc05a75673744af454049601855ab0d5fc0d1ed804644af4540de4d017aab0d5fc0a85725ec36af4540f9d5c166a50d5fc0a82913c836af4540ffdab05ca50d5fc0e84eb0ff3aaf45404b557f29a80d5fc0b2c524123baf4540bc838e0ca80d5fc05a75673744af4540
  bbox:
  - -124.2135911
  - 43.3688593
  - -124.2132179
  - 43.3692711
  index_anchor_offset_m: 9.64
---

# 84002971 — Marshfield Hotel

275 Broadway, Coos Bay, Coos County, Oregon.

Status **finished**. GERS `0a670d11-87b2-4049-a821-fc7731831a1f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002971.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: REAR-WING STEPPING: uniform 27m extrusion split into 9-storey tower (west strip) + 3-storey wing (SE block, 11.4m) per Sec7 central tower/3-storey rear wing; front corrected to east facade (faces east, 7 bays), monitor centred on tower, azimuth to east front
