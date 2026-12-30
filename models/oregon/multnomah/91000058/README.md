---
nrhp_ref: '91000058'
nrhp_refs_all:
- '91000058'
name: New Houston Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 230 NW Sixth Ave.
gers_id: bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7
status: finished
publishable: true
held_reason: null
lon: -122.67618997142857
lat: 45.524992857142855
eave_height_m: 15.8
total_height_m: 16.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000058
  review: pipeline/manual-review/91000058-REVIEW.md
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
source_script: pipeline/manual/91000058.py
model_file: models/oregon/multnomah/models-by-gers/bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67618997142857
  lat: 45.524992857142855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000045c4831c4aab5ec090cd9f8037c34640da5548f949ab5ec0e84b6f7f2ec3464006b6eff645ab5ec06bfc789e2ec34640fb6fca8143ab5ec03673edb02ec34640dd280d9043ab5ec0992cee3f32c3464066de05a543ab5ec072b4f4b237c3464045c4831c4aab5ec090cd9f8037c34640
  bbox:
  - -122.6763984
  - 45.5248565
  - -122.6759953
  - 45.5251373
  index_anchor_offset_m: 6.47
---

# 91000058 — New Houston Hotel

230 NW Sixth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000058.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
