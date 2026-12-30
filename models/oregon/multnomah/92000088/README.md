---
nrhp_ref: '92000088'
nrhp_refs_all:
- '92000088'
name: Autzen, Thomas J., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2425 NE. Alameda
gers_id: 48306f94-50a2-4b82-a76a-ca69392a9f8a
status: finished
publishable: true
held_reason: null
lon: -122.64031726
lat: 45.55155152
eave_height_m: 7.2
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000088
  review: pipeline/manual-review/92000088-REVIEW.md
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
source_script: pipeline/manual/92000088.py
model_file: models/oregon/multnomah/models-by-gers/48306f94-50a2-4b82-a76a-ca69392a9f8a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64031726
  lat: 45.55155152
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a00000081f7448df8a85ec0755b22179cc64640b5d32016fba85ec0fd38f5dc9dc64640498dbfa3fca85ec0462575029ac64640ba4269b9fda85ec094c2bcc799c64640675eb301fda85ec0ea20af0793c646406eb191dafaa85ec02667727b93c646403ece3461fba85ec0e2ef726c98c6464056b77a4efaa85ec0b1c1c2499ac6464009c1aa7af9a85ec0403a2b5899c6464081f7448df8a85ec0755b22179cc64640
  bbox:
  - -122.6404861
  - 45.551362
  - -122.6401704
  - 45.5516926
  index_anchor_offset_m: 6.84
---

# 92000088 — Autzen, Thomas J., House

2425 NE. Alameda, Portland, Multnomah County, Oregon.

Status **finished**. GERS `48306f94-50a2-4b82-a76a-ca69392a9f8a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000088.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
