---
nrhp_ref: '79002037'
nrhp_refs_all:
- '79002037'
name: Caton, Jesse H., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 602 NW 4th St.
gers_id: dca1a881-5e74-4c17-978b-0c3e35b99bae
status: finished
publishable: true
held_reason: null
lon: -123.25961707368421
lat: 44.569851463157896
eave_height_m: 6.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002037
  review: pipeline/manual-review/79002037-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002037.py
model_file: models/oregon/benton/models-by-gers/dca1a881-5e74-4c17-978b-0c3e35b99bae.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.25961707368421
  lat: 44.569851463157896
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000d2e4bdc59ed05ec097587446ef4846403eb2b96a9ed05ec074b0a316ef484640971128ac9ed05ec02170c916ee484640095d78149dd05ec00a1a8e42ed484640157e5f129dd05ec0da95f14aed484640df6a9db89cd05ec0e06cce1ced4846402d7eae119cd05ec00828c3a7ef4846400fc1278c9cd05ec0a348ade6ef4846401b9df3539cd05ec0f65a75c2f048464051267f419cd05ec0fc5f64b8f0484640a5f9635a9bd05ec0651e543df448464091ad78349fd05ec0351eb63ef6484640fca5eac39fd05ec06bf5300ff4484640eab35e679ed05ec0d74fff59f3484640afc9bf3b9ed05ec0487b7203f448464003e55bc49cd05ec0d11cfe3ff348464068aacc399dd05ec06181f975f1484640445b84189ed05ec09cc7bce9f1484640d2e4bdc59ed05ec097587446ef484640
  bbox:
  - -123.2597513
  - 44.5697361
  - -123.259482
  - 44.5700148
  index_anchor_offset_m: 5.44
---

# 79002037 — Caton, Jesse H., House

602 NW 4th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `dca1a881-5e74-4c17-978b-0c3e35b99bae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002037.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
