---
nrhp_ref: '80003372'
nrhp_refs_all:
- '80003372'
name: Odd Fellows Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1019 SW 10th Ave.
gers_id: 9517cdd1-4fe4-4173-93ee-899985da2a62
status: finished
publishable: true
held_reason: null
lon: -122.68373005714285
lat: 45.51782272857143
eave_height_m: 24.5
total_height_m: 26.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003372
  review: pipeline/manual-review/80003372-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003372.py
model_file: models/oregon/multnomah/models-by-gers/9517cdd1-4fe4-4173-93ee-899985da2a62.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68373005714285
  lat: 45.51782272857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e000000e949f48dc3ab5ec0e77f03a447c24640d8f50b76c3ab5ec041cb040d47c246402b2515d7c2ab5ec088354bb846c246405531957ec2ab5ec0c44dfc0747c246402c2b4d4ac1ab5ec0d09f916346c24640bbfc3d67c1ab5ec0d0155bf745c24640cdf40137c1ab5ec05fa230de45c2464015c440d7beab5ec0f5c3639a44c246406acb6f87bcab5ec050c2f1214dc2464008382971c2ab5ec007f0164850c2464066378eb3c4ab5ec0645930f147c246404eb0a481c4ab5ec0c96658d647c24640b9d9c46ec4ab5ec00b84f81b48c24640e949f48dc3ab5ec0e77f03a447c24640
  bbox:
  - -122.6838807
  - 45.5177186
  - -122.6833819
  - 45.518075
  index_anchor_offset_m: 11.76
---

# 80003372 — Odd Fellows Building

1019 SW 10th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9517cdd1-4fe4-4173-93ee-899985da2a62`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003372.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
