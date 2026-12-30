---
nrhp_ref: '82003754'
nrhp_refs_all:
- '82003754'
- '79002150'
name: Shaniko Historic District
state: oregon
county: Wasco
county_slug: wasco
city: Shaniko
address: US 97 and OR 218
gers_id: 74b91205-5c87-4794-a183-c7545b8f63e9
status: finished
publishable: true
held_reason: null
lon: -120.75283560000001
lat: 45.00376001428572
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003754
  review: pipeline/manual-review/82003754-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: district merged block
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: held — HELD historic district:19 properties; footprint 583m2
    is a merged block,not a single NRHP building | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/82003754.py
model_file: models/oregon/wasco/models-by-gers/74b91205-5c87-4794-a183-c7545b8f63e9.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -120.75283560000001
  lat: 45.00376001428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d75647e92d305ec01b29006b7a8046409915e52d32305ec03870bd5c7a8046405238712832305ec08d4c7622778046406d08e9842b305ec0abc1453877804640aee06d942b305ec059a4897780804640d15158f32d305ec01ee8fc6f80804640d75647e92d305ec01b29006b7a804640
  bbox:
  - -120.7530627
  - 45.0036357
  - -120.7526562
  - 45.0039205
  index_anchor_offset_m: 11.12
---

# 82003754 — Shaniko Historic District

US 97 and OR 218, Shaniko, Wasco County, Oregon.

Status **finished**. GERS `74b91205-5c87-4794-a183-c7545b8f63e9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003754.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

district merged block

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Footprint mismatch: district merged block

## Judge / review summary

Review verdicts: Verdict: held — HELD historic district:19 properties; footprint 583m2 is a merged block,not a single NRHP building | Verdict: held
