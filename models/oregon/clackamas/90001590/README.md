---
nrhp_ref: '90001590'
nrhp_refs_all:
- '90001590'
name: Clark, Elizabeth, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 812 John Adams St.
gers_id: 0d31292b-5f3b-4d30-abc8-c1f14e745a57
status: finished
publishable: true
held_reason: null
lon: -122.60298978461539
lat: 45.3567264
eave_height_m: 6.4
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001590
  review: pipeline/manual-review/90001590-REVIEW.md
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
source_script: pipeline/manual/90001590.py
model_file: models/oregon/clackamas/models-by-gers/0d31292b-5f3b-4d30-abc8-c1f14e745a57.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60298978461539
  lat: 45.3567264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000078e9cb7795a65ec0e954432cacad46409bbc129296a65ec01e4e603aadad464089096af896a65ec03177d267acad4640a736829e97a65ec0a7a73407adad46406ae7ea7d99a65ec009d68228a9ad4640416e75ef97a65ec01514ababa7ad4640e190b2ea98a65ec0bd5e5095a5ad46407d58141b98a65ec0b24005d1a4ad46402a464c3f97a65ec04656c8a6a6ad4640b85c589297a65ec0d46cd4f9a6ad4640ca0f012c97a65ec01542bdcfa7ad464089aaa97697a65ec0dae15410a8ad464078e9cb7795a65ec0e954432cacad4640
  bbox:
  - -122.6031184
  - 45.3565923
  - -122.6028728
  - 45.356849
  index_anchor_offset_m: 3.8
---

# 90001590 — Clark, Elizabeth, House

812 John Adams St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `0d31292b-5f3b-4d30-abc8-c1f14e745a57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001590.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
