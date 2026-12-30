---
nrhp_ref: '87002504'
nrhp_refs_all:
- '87002504'
name: Sacred Heart Church
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: 316 W. Benham
gers_id: d494fa5d-a125-485b-8847-f46ad7614ecc
status: finished
publishable: true
held_reason: null
lon: -104.71462231999999
lat: 47.10768402
eave_height_m: 3.41
total_height_m: 13.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002504
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002504.py
model_file: models/montana/dawson/models-by-gers/d494fa5d-a125-485b-8847-f46ad7614ecc.gltf
index: models/montana/dawson/index.yaml
anchor:
  lon: -104.71462231999999
  lat: 47.10768402
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000013b9226b92d5ac02f8b89cdc78d4740aa69728cbf2d5ac0d2890453cd8d47400eb67d34c12d5ac0994fb1c5c98d47409a2732ceba2d5ac060915f3fc48d4740013b9226b92d5ac02f8b89cdc78d4740
  bbox:
  - -104.7149173
  - 47.1075515
  - -104.7144257
  - 47.1078285
  index_anchor_offset_m: 3.79
---

# 87002504 — Sacred Heart Church

316 W. Benham, Glendive, Dawson County, Montana.

Status **finished**. GERS `d494fa5d-a125-485b-8847-f46ad7614ecc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002504.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large rectangular masonry church with gable roof, bell tower, large concrete step entryway, arched windows
- Structure has three front bays and eight side bays
- centered concrete semi-circular arch enclosing a circular stained glass window
- large entablature separates upper and lower halves of front facade
- foursquare hipped roof campanile tower
- blind arcade corbelling under overhanging bracketed eaves

## Gaps

- Tower within footprint rectangle SW rear corner (no protrusion in Overture/OSM polygon); nave roof stops at tower.
- Overture ML height 3.41m rejected; eave/ridge/tower photo proportion vs 14.44m front width.
- NE side + rear fenestration mirrored/inferred (unseen). Rose arch ring is full disc behind entablature, photo arch semicircular.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
