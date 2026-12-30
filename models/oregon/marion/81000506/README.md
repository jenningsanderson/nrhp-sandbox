---
nrhp_ref: '81000506'
nrhp_refs_all:
- '81000506'
name: Cross, Curtis, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1635 Fairmount Ave., S.
gers_id: 0b593b39-5027-4e42-a683-d507e2977ec1
status: finished
publishable: true
held_reason: null
lon: -123.04924555555554
lat: 44.92505633333334
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000506
  review: pipeline/manual-review/81000506-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000506.py
model_file: models/oregon/marion/models-by-gers/0b593b39-5027-4e42-a683-d507e2977ec1.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04924555555554
  lat: 44.92505633333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e0a128d027c35ec0b403ae2b6676464023f94a2025c35ec04390831266764640527de71725c35ec0e353008c677646408e95986725c35ec0b3cf639467764640ed9dd15625c35ec0dbfae93f6b764640807f4a9528c35ec04c6e14596b76464039b9dfa128c35ec05393e00d697646403faa61bf27c35ec083177d0569764640e0a128d027c35ec0b403ae2b66764640
  bbox:
  - -123.049355
  - 44.92499
  - -123.049139
  - 44.925151
  index_anchor_offset_m: 1.27
---

# 81000506 — Cross, Curtis, House

1635 Fairmount Ave., S., Salem, Marion County, Oregon.

Status **finished**. GERS `0b593b39-5027-4e42-a683-d507e2977ec1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000506.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
