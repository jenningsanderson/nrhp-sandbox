---
nrhp_ref: '97000897'
nrhp_refs_all:
- '97000897'
name: Arlington Hotel
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 131 W. Main St.
gers_id: 8a2b7418-cb13-41d5-962e-2a23a4447f6e
status: finished
publishable: true
held_reason: null
lon: -119.19649411428573
lat: 45.74253838571428
eave_height_m: 7
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000897
  review: pipeline/manual-review/97000897-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000897.py
model_file: models/oregon/umatilla/models-by-gers/8a2b7418-cb13-41d5-962e-2a23a4447f6e.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -119.19649411428573
  lat: 45.74253838571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000afee586c93cc5dc0d6cb4aee0bdf46409675a49f95cc5dc07795ffda0bdf4640e95cf69095cc5dc031adf2a908df464003c875f890cc5dc04318e4d308df4640eb9cb00e91cc5dc04c6c3eae0ddf4640eaaae57393cc5dc02ff76e980ddf4640afee586c93cc5dc0d6cb4aee0bdf4640
  bbox:
  - -119.1966323
  - 45.7424519
  - -119.1963483
  - 45.742605
  index_anchor_offset_m: 3.91
---

# 97000897 — Arlington Hotel

131 W. Main St., Echo, Umatilla County, Oregon.

Status **finished**. GERS `8a2b7418-cb13-41d5-962e-2a23a4447f6e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000897.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
