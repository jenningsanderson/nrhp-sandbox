---
nrhp_ref: '74001699'
nrhp_refs_all:
- '74001699'
name: Conser, Jacob, House
state: oregon
county: Marion
county_slug: marion
city: Jefferson
address: 114 Main St.
gers_id: 128ba6e0-fc41-409c-8a06-f0f17421859d
status: finished
publishable: true
held_reason: null
lon: -123.01258515555554
lat: 44.71970858888889
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001699
  review: pipeline/manual-review/74001699-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001699.py
model_file: models/oregon/marion/models-by-gers/128ba6e0-fc41-409c-8a06-f0f17421859d.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.01258515555554
  lat: 44.71970858888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000c754b07cccc05ec0cb8ba779225c4640f587c157cfc05ec04e0e9f74225c4640d729fb53cfc05ec0bbbc94151e5c464018ffe329d0c05ec026fdbd141e5c46405ac05f27d0c05ec03a741f251b5c464061a010a6cdc05ec0223251291b5c464014beadaacdc05ec0ef535568205c4640d375977accc05ec019d3026a205c4640c754b07cccc05ec0cb8ba779225c4640
  bbox:
  - -123.0127053
  - 44.7195784
  - -123.0124804
  - 44.7198021
  index_anchor_offset_m: 1.56
---

# 74001699 — Conser, Jacob, House

114 Main St., Jefferson, Marion County, Oregon.

Status **finished**. GERS `128ba6e0-fc41-409c-8a06-f0f17421859d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001699.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
