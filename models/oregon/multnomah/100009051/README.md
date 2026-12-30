---
nrhp_ref: '100009051'
nrhp_refs_all:
- '100009051'
name: Pepper, Jim, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 10809 NE Fremont St.
gers_id: a012b6ec-d423-4ce1-ad77-d9dcb724ff0e
status: finished
publishable: true
held_reason: null
lon: -122.55143215714286
lat: 45.548564428571424
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009051
  review: pipeline/manual-review/100009051-REVIEW.md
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
source_script: pipeline/manual/100009051.py
model_file: models/oregon/multnomah/models-by-gers/a012b6ec-d423-4ce1-ad77-d9dcb724ff0e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.55143215714286
  lat: 45.548564428571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000003a1966b249a35ec00e3d732035c6464087fbc8ad49a35ec0dca62ecf39c646403f0114234ba35ec030a589d239c646406880c1244ba35ec0602f5e3d38c6464092a0aea44ba35ec08aae0b3f38c646401b3f9ea74ba35ec0f7faa42435c646403a1966b249a35ec00e3d732035c64640
  bbox:
  - -122.5514926
  - 45.5484963
  - -122.551372
  - 45.5486396
  index_anchor_offset_m: 2.25
---

# 100009051 — Pepper, Jim, House

10809 NE Fremont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a012b6ec-d423-4ce1-ad77-d9dcb724ff0e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009051.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
