---
nrhp_ref: '89000122'
nrhp_refs_all:
- '89000122'
name: Kershaw, Dr. Andrew, House
state: oregon
county: Yamhill
county_slug: yamhill
city: Willamina
address: 472 E. Main St.
gers_id: 32aa6f02-4add-4670-8e30-88e2ac0d7b81
status: finished
publishable: true
held_reason: null
lon: -123.4815496
lat: 45.0804214
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000122
  review: pipeline/manual-review/89000122-REVIEW.md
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
source_script: pipeline/manual/89000122.py
model_file: models/oregon/yamhill/models-by-gers/32aa6f02-4add-4670-8e30-88e2ac0d7b81.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.4815496
  lat: 45.0804214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005f7afb73d1de5ec0494739984d8a464005fbaf73d3de5ec0cd599f724c8a4640be688f17d2de5ec09ab4a9ba478a464019e8da17d0de5ec016a243e0488a46405f7afb73d1de5ec0494739984d8a4640
  bbox:
  - -123.481656
  - 45.080314
  - -123.481451
  - 45.080493
  index_anchor_offset_m: 2.0
---

# 89000122 — Kershaw, Dr. Andrew, House

472 E. Main St., Willamina, Yamhill County, Oregon.

Status **finished**. GERS `32aa6f02-4add-4670-8e30-88e2ac0d7b81`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000122.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
