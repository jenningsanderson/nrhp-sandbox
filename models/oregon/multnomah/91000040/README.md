---
nrhp_ref: '91000040'
nrhp_refs_all:
- '91000040'
name: Del Rey Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2555 NE Glisan St.
gers_id: 564e37de-345a-4b74-b4aa-7aaed4a5b50b
status: finished
publishable: true
held_reason: null
lon: -122.6395654235294
lat: 45.526971435294115
eave_height_m: 7.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000040
  review: pipeline/manual-review/91000040-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000040.py
model_file: models/oregon/multnomah/models-by-gers/564e37de-345a-4b74-b4aa-7aaed4a5b50b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6395654235294
  lat: 45.526971435294115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000009f24b8eceba85ec0ee320dd473c34640380884e7efa85ec0ae0a79a97dc346406621f076f3a85ec05c74b2d47ac34640ea6404aff1a85ec08e661b6e76c3464097b1fc54f0a85ec040dd408177c346407f130a11f0a85ec0f9307bd976c34640d86fdc18f1a85ec0a019c40776c3464080e89326efa85ec04ffffe3971c3464092ccea1deea85ec0a816b60b72c34640333a7bc2eda85ec043c70e2a71c34640976945e5f0a85ec0680586ac6ec3464056ae015befa85ec0d56bc4dd6ac346401719d302eaa85ec0504dee1c6fc346409fc893a4eba85ec0018a912573c34640c889c0a2eca85ec0e32e675b72c3464069c6a2e9eca85ec06697b90a73c346409f24b8eceba85ec0ee320dd473c34640
  bbox:
  - -122.6398599
  - 45.5266988
  - -122.6392829
  - 45.5272724
  index_anchor_offset_m: 3.86
---

# 91000040 — Del Rey Apartments

2555 NE Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `564e37de-345a-4b74-b4aa-7aaed4a5b50b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000040.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
