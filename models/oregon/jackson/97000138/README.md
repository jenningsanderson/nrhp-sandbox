---
nrhp_ref: '97000138'
nrhp_refs_all:
- '97000138'
name: Faber, Edward Charles, House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 445 Manzanita St.
gers_id: 1c19a545-eb96-4bc5-b52f-ae5c33737e2b
status: finished
publishable: true
held_reason: null
lon: -122.9148518
lat: 42.37702116
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000138
  review: pipeline/manual-review/97000138-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000138.py
model_file: models/oregon/jackson/models-by-gers/1c19a545-eb96-4bc5-b52f-ae5c33737e2b.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.9148518
  lat: 42.37702116
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f35487dc8cba5ec09c08d1104430454010ad156d8eba5ec01f91007f423045408e5e68098dba5ec0159392793f3045403c6645798bba5ec0910a630b41304540f35487dc8cba5ec09c08d11044304540
  bbox:
  - -122.914943
  - 42.3769371
  - -122.9147628
  - 42.3770772
  index_anchor_offset_m: 1.56
---

# 97000138 — Faber, Edward Charles, House

445 Manzanita St., Central Point, Jackson County, Oregon.

Status **finished**. GERS `1c19a545-eb96-4bc5-b52f-ae5c33737e2b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000138.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
