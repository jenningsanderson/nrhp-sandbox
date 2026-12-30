---
nrhp_ref: '91000781'
nrhp_refs_all:
- '91000781'
name: Blomeen, Oscar, House
state: washington
county: King
county_slug: king
city: Auburn
address: 324 B St. NE.
gers_id: 4a72cd33-ee7d-4947-b861-5b59c9de6bae
status: finished
publishable: true
held_reason: null
lon: -122.22761319230769
lat: 47.31092505384615
eave_height_m: 5.7
total_height_m: 10.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000781
  review: pipeline/manual-review/91000781-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/91000781.py
model_file: models/washington/king/models-by-gers/4a72cd33-ee7d-4947-b861-5b59c9de6bae.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.22761319230769
  lat: 47.31092505384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000016399f958f8e5ec032f499fdcba74740631b02918f8e5ec06629fe94cfa74740af95d05d928e5ec08470bb86cfa7474003942b61928e5ec03e9c1b2ecda7474097811486928e5ec0b55cecaccca747407f3f468a928e5ec02c1dbd2bcca74740d9cf6229928e5ec0c2c82654cba74740a48e8eab918e5ec0747396fecaa747405c3eed4b918e5ec0747396fecaa747401b0a44f4908e5ec02ddb3d2fcba74740e60d8bac908e5ec027327381cba74740c265ba7c908e5ec04a3668f9cba7474016399f958f8e5ec032f499fdcba74740
  bbox:
  - -122.2276941
  - 47.3108824
  - -122.2275126
  - 47.3110224
  index_anchor_offset_m: 0.01
---

# 91000781 — Blomeen, Oscar, House

324 B St. NE., Auburn, King County, Washington.

Status **finished**. GERS `4a72cd33-ee7d-4947-b861-5b59c9de6bae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000781.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- House delineated inside footprint incl veranda/tower; garage/contributing + rear house not modelled
- Interior hospital rooms not modelled

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
