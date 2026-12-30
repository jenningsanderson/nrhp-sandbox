---
nrhp_ref: '100001772'
nrhp_refs_all:
- '100001772'
name: Reed-Cobb-Bowser House and Barn
state: oregon
county: Josephine
county_slug: josephine
city: Merlin
address: 1700 Merlin Rd.
gers_id: 6129151b-3194-43b3-9215-078300ead096
status: finished
publishable: true
held_reason: null
lon: -123.39818145555556
lat: 42.50546167777778
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001772
  review: pipeline/manual-review/100001772-REVIEW.md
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
source_script: pipeline/manual/100001772.py
model_file: models/oregon/josephine/models-by-gers/6129151b-3194-43b3-9215-078300ead096.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.39818145555556
  lat: 42.50546167777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000003e44fef47ad95ec0e7ccd13eb140454063c4f47379d95ec02d173b2bb3404540506ad4e87ad95ec0b5da68a5b540454085f0c39c7bd95ec068cd8fbfb440454091f7054f7cd95ec04af663eeb5404540ef80a1fd7ed95ec0936c1a80b240454061e3fa777dd95ec0473767e9af404540a95379967bd95ec004842051b24045403e44fef47ad95ec0e7ccd13eb1404540
  bbox:
  - -123.3983759
  - 42.5053684
  - -123.3980379
  - 42.5055521
  index_anchor_offset_m: 2.14
---

# 100001772 — Reed-Cobb-Bowser House and Barn

1700 Merlin Rd., Merlin, Josephine County, Oregon.

Status **finished**. GERS `6129151b-3194-43b3-9215-078300ead096`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001772.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
