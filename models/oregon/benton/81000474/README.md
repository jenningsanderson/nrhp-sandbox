---
nrhp_ref: '81000474'
nrhp_refs_all:
- '81000474'
name: Hadley-Locke House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 704 NW 9th St.
gers_id: 131787fb-a313-45d4-812c-ac1a41d9886d
status: finished
publishable: true
held_reason: null
lon: -123.26476894615385
lat: 44.57178755384616
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000474
  review: pipeline/manual-review/81000474-REVIEW.md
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
source_script: pipeline/manual/81000474.py
model_file: models/oregon/benton/models-by-gers/131787fb-a313-45d4-812c-ac1a41d9886d.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26476894615385
  lat: 44.57178755384616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000628731e9efd05ec00b30873831494640fa0ed99bf3d05ec0457012393349464071fa1f05f4d05ec070f5f7ad314946407819b446f3d05ec0ede8c946314946408396bf8cf3d05ec0f3ab39403049464048afbc9af2d05ec041ed5cbd2f494640601f9dbaf2d05ec0892991442f494640318793eaf1d05ec0a1e128d42e494640c6014fb5f1d05ec06b3ef89a2f49464061f7c209f1d05ec0e22cdb3d2f4946406d01a1f5f0d05ec0ca46318a2f4946406744696ff0d05ec0352b36412f494640628731e9efd05ec00b30873831494640
  bbox:
  - -123.2648938
  - 44.5717416
  - -123.264643
  - 44.5718757
  index_anchor_offset_m: 1.8
---

# 81000474 — Hadley-Locke House

704 NW 9th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `131787fb-a313-45d4-812c-ac1a41d9886d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000474.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
