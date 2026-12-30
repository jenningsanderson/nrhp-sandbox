---
nrhp_ref: '00001022'
nrhp_refs_all:
- '00001022'
name: Tichner, Abraham, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 114 SW Kingston Ave.
gers_id: 7d5af25d-a027-498f-8fde-77fdf95b75ba
status: finished
publishable: true
held_reason: null
lon: -122.7064194
lat: 45.52329108
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001022
  review: pipeline/manual-review/00001022-REVIEW.md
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
source_script: pipeline/manual/00001022.py
model_file: models/oregon/multnomah/models-by-gers/7d5af25d-a027-498f-8fde-77fdf95b75ba.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7064194
  lat: 45.52329108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000cd7bf72235ad5ec0c5a5cfb3fec246407f349c3237ad5ec0952133bcfec2464090717b3837ad5ec0c7df51befbc246405511137937ad5ec05b9f28bffbc2464049f02b7b37ad5ec0e5b67d8ffac24640f6acb54137ad5ec050f7a68efac2464049ab104537ad5ec0211d1ec2f8c24640eaa80fc935ad5ec0a49f15bdf8c246407f68e6c935ad5ec09fe2dd36f8c24640f18288d434ad5ec0b724ac32f8c2464009c556d034ad5ec0fdca3967fac24640bb86cf8c34ad5ec0680b6366fac246406888748934ad5ec0209be447fcc246408099942735ad5ec0ded9684afcc24640cd7bf72235ad5ec0c5a5cfb3fec24640
  bbox:
  - -122.7065113
  - 45.5231994
  - -122.7063316
  - 45.5233989
  index_anchor_offset_m: 0.24
---

# 00001022 — Tichner, Abraham, House

114 SW Kingston Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7d5af25d-a027-498f-8fde-77fdf95b75ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001022.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
