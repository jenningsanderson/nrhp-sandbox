---
nrhp_ref: '80003344'
nrhp_refs_all:
- '80003344'
name: Booth, Dr. J. C., House
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: 486 Park St.
gers_id: 41c14a16-4dcd-4fcc-84ff-545fcf6c3e7c
status: finished
publishable: true
held_reason: null
lon: -122.90590166666668
lat: 44.54111555555556
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003344
  review: pipeline/manual-review/80003344-REVIEW.md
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
source_script: pipeline/manual/80003344.py
model_file: models/oregon/linn/models-by-gers/41c14a16-4dcd-4fcc-84ff-545fcf6c3e7c.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.90590166666668
  lat: 44.54111555555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000153b1a87fab95ec09d9e7763414546401c60e63bf8b95ec06d1adb6b41454640ecdb4944f8b95ec08997a77345454640f7216fb9fab95ec0e89fe06245454640f7216fb9fab95ec0d177b7b24445464038f7578ffbb95ec0d177b7b2444546405039268bfbb95ec04910ae8042454640153b1a87fab95ec0198c118942454640153b1a87fab95ec09d9e776341454640
  bbox:
  - -122.905979
  - 44.541058
  - -122.905776
  - 44.541182
  index_anchor_offset_m: 2.22
---

# 80003344 — Booth, Dr. J. C., House

486 Park St., Lebanon, Linn County, Oregon.

Status **finished**. GERS `41c14a16-4dcd-4fcc-84ff-545fcf6c3e7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003344.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
