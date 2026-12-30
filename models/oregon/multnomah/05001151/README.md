---
nrhp_ref: '05001151'
nrhp_refs_all:
- '05001151'
name: Portland Garden Club
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1132 SW Vista Ave.
gers_id: e132c134-e7d6-439e-90d0-2bd2e03417a1
status: finished
publishable: true
held_reason: null
lon: -122.69794837333333
lat: 45.52008874
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001151
  review: pipeline/manual-review/05001151-REVIEW.md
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
source_script: pipeline/manual/05001151.py
model_file: models/oregon/multnomah/models-by-gers/e132c134-e7d6-439e-90d0-2bd2e03417a1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69794837333333
  lat: 45.52008874
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000a4e59bc8a7ac5ec093cdb0ac8fc24640ce6449caa7ac5ec07f3caa5093c2464025e65949abac5ec0977e784c93c24640baa5304aabac5ec07eac3b7194c2464031a880c5abac5ec07eac3b7194c24640258799c7abac5ec0d6d127a897c246404e2e217aadac5ec01893a3a597c2464024af7378adac5ec05bbcb3d194c2464042b11534adac5ec0ef7b8ad294c2464024534f30adac5ec0da09e5338fc2464013bde71bacac5ec06fc9bb348fc246407efd101bacac5ec046da7c128ec24640bb7aba5faaac5ec0051901158ec246401a9afc60aaac5ec03fcf55a98fc24640a4e59bc8a7ac5ec093cdb0ac8fc24640
  bbox:
  - -122.6980882
  - 45.5199607
  - -122.6977407
  - 45.5202532
  index_anchor_offset_m: 4.23
---

# 05001151 — Portland Garden Club

1132 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e132c134-e7d6-439e-90d0-2bd2e03417a1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001151.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
