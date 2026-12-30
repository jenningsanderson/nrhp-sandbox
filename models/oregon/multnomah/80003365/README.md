---
nrhp_ref: '80003365'
nrhp_refs_all:
- '80003365'
name: Gilbert Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 319 SW Taylor St.
gers_id: 295f98db-0158-4fd0-a974-73f370c183ce
status: finished
publishable: true
held_reason: null
lon: -122.67648951999999
lat: 45.51715816
eave_height_m: 13.2
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003365
  review: pipeline/manual-review/80003365-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003365.py
model_file: models/oregon/multnomah/models-by-gers/295f98db-0158-4fd0-a974-73f370c183ce.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67648951999999
  lat: 45.51715816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000bd87f0d448ab5ec016342db132c2464007c83c974eab5ec091a5c5cf35c246402bb28cc34fab5ec0ed44ee8e31c246401612d5004aab5ec071d355702ec24640bd87f0d448ab5ec016342db132c24640
  bbox:
  - -122.6767434
  - 45.5170422
  - -122.6763203
  - 45.5172672
  index_anchor_offset_m: 3.32
---

# 80003365 — Gilbert Building

319 SW Taylor St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `295f98db-0158-4fd0-a974-73f370c183ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003365.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
