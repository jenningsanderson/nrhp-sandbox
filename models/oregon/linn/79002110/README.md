---
nrhp_ref: '79002110'
nrhp_refs_all:
- '79002110'
name: Methodist Episcopal Church South
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 238 E. 3rd St
gers_id: 95d53f37-da19-4110-bce6-6350c9333f92
status: finished
publishable: true
held_reason: null
lon: -123.10218496666668
lat: 44.63592803333333
eave_height_m: 5.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002110
  review: pipeline/manual-review/79002110-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002110.py
model_file: models/oregon/linn/models-by-gers/95d53f37-da19-4110-bce6-6350c9333f92.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.10218496666668
  lat: 44.63592803333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007f8f55a588c65ec08caa155c62514640c60d092989c65ec0a1eea8d667514640d75e55078ac65ec08f83b7ac6751464042cd902a8ac65ec0b2c92b2169514640b36b312e8bc65ec065a2adef68514640541edd088bc65ec0d1e80e62675146407767edb68bc65ec024b9574167514640ee27be358bc65ec0ec2818df615146407f8f55a588c65ec08caa155c62514640
  bbox:
  - -123.1022775
  - 44.6357993
  - -123.1020902
  - 44.6360208
  index_anchor_offset_m: 4.33
---

# 79002110 — Methodist Episcopal Church South

238 E. 3rd St, Albany, Linn County, Oregon.

Status **finished**. GERS `95d53f37-da19-4110-bce6-6350c9333f92`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002110.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
