---
nrhp_ref: '81000502'
nrhp_refs_all:
- '81000502'
name: Bents, Frederick, House
state: oregon
county: Marion
county_slug: marion
city: Aurora
address: 22776 Bents Rd., NE
gers_id: 784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29
status: finished
publishable: true
held_reason: null
lon: -122.80858028181818
lat: 45.25025012727273
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000502
  review: pipeline/manual-review/81000502-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000502.py
model_file: models/oregon/marion/models-by-gers/784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.80858028181818
  lat: 45.25025012727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000020d9b7eec1b35ec05b74571b08a046401aa6b6d4c1b35ec074d602d605a0464094eef840bcb35ec01558005306a04640525b8f67bcb35ec0a2629cbf09a04640ec4493d5beb35ec0d7bd158909a04640d4ebbbc7beb35ec0e457625408a04640d91b21a8bfb35ec0f061404008a0464015d8adafbfb35ec0de0abcee08a04640cdddf824c1b35ec0c69adbce08a046405c81d71dc1b35ec025ebcb2d08a0464020d9b7eec1b35ec05b74571b08a04640
  bbox:
  - -122.8087117
  - 45.2501781
  - -122.8083651
  - 45.2502975
  index_anchor_offset_m: 4.66
---

# 81000502 — Bents, Frederick, House

22776 Bents Rd., NE, Aurora, Marion County, Oregon.

Status **finished**. GERS `784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000502.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
