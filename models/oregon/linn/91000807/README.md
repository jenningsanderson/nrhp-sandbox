---
nrhp_ref: '91000807'
nrhp_refs_all:
- '91000807'
name: First Baptist Church of Brownsville
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: 515 N. Main St.
gers_id: 282a47b1-6637-4611-8b73-c50b1da981e4
status: finished
publishable: true
held_reason: null
lon: -122.9847456909091
lat: 44.39546697272727
eave_height_m: 6.4
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000807
  review: pipeline/manual-review/91000807-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 19.3x19.3m area 328m2 with north bump; nave+transept composed inside,
    tower at SW notch corner
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000807.py
model_file: models/oregon/linn/models-by-gers/282a47b1-6637-4611-8b73-c50b1da981e4.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.9847456909091
  lat: 44.39546697272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000858373fc06bf5ec0ec1bf3959b324640632c2ee903bf5ec0dade13909b3246407b6efce403bf5ec013e51c86a0324640f2e379ba04bf5ec03d64ca87a032464027840eba04bf5ec0f583ba48a132464038e9c77006bf5ec04882154ca13246400349337106bf5ec09c9a159ba03246406d5512d907bf5ec05ad9999da0324640c0536ddc07bf5ec0c23ae9d89c324640f1c39cfb06bf5ec098bb3bd79c324640858373fc06bf5ec0ec1bf3959b324640
  bbox:
  - -122.9848548
  - 44.3953724
  - -122.9846127
  - 44.3955474
  index_anchor_offset_m: 0.96
---

# 91000807 — First Baptist Church of Brownsville

515 N. Main St., Brownsville, Linn County, Oregon.

Status **finished**. GERS `282a47b1-6637-4611-8b73-c50b1da981e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000807.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.3x19.3m area 328m2 with north bump; nave+transept composed inside, tower at SW notch corner

## Gaps

- Overture height 3.7m contradicted by tower ~50ft text; modelled 15.9m
- Tracery/hood molds simplified to arched panels

## Judge / review summary

independentReview: recorded (separate agent)
