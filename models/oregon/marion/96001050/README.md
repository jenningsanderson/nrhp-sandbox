---
nrhp_ref: '96001050'
nrhp_refs_all:
- '96001050'
name: Victor Point School
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 1175 Victor Point Rd., SE
gers_id: 8c75920a-5e2d-41f9-a926-eb7962cbad29
status: finished
publishable: true
held_reason: null
lon: -122.75521140000001
lat: 44.9163384
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001050
  review: pipeline/manual-review/96001050-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT
    independent review independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001050.py
model_file: models/oregon/marion/models-by-gers/8c75920a-5e2d-41f9-a926-eb7962cbad29.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.75521140000001
  lat: 44.9163384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000000fb4024356b05ec016889e9449754640884cf91054b05ec016889e9449754640884cf91054b05ec0f14927124c7546400fb4024356b05ec0f14927124c7546400fb4024356b05ec016889e9449754640
  bbox:
  - -122.755265
  - 44.916308
  - -122.755131
  - 44.916384
  index_anchor_offset_m: 1.35
---

# 96001050 — Victor Point School

1175 Victor Point Rd., SE, Silverton, Marion County, Oregon.

Status **finished**. GERS `8c75920a-5e2d-41f9-a926-eb7962cbad29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001050.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Address across road assumptive (1156 vs 1175)

## Judge / review summary

independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review independentReview: recorded (separate agent)
