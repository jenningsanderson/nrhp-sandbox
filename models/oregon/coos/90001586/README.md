---
nrhp_ref: '90001586'
nrhp_refs_all:
- '90001586'
name: Black, A. H. and Company, Building
state: oregon
county: Coos
county_slug: coos
city: Myrtle Point
address: 531 Spruce St.
gers_id: 728076b7-1a4d-422c-ba77-b20942e75151
status: finished
publishable: true
held_reason: null
lon: -124.14108614285715
lat: 43.065108300000006
eave_height_m: 8.5
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001586
  review: pipeline/manual-review/90001586-REVIEW.md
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
source_script: pipeline/manual/90001586.py
model_file: models/oregon/coos/models-by-gers/728076b7-1a4d-422c-ba77-b20942e75151.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.14108614285715
  lat: 43.065108300000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002750c42206095fc00300112c5888454085dcfb0a08095fc03e46d49f58884540cc15945808095fc0695b28f455884540f6f065a208095fc07c2eae4c538845404f22c2bf08095fc00674154152884540bbf5f5d706095fc05fed28ce518845402750c42206095fc00300112c58884540
  bbox:
  - -124.141159
  - 43.0649965
  - -124.1409995
  - 43.0652046
  index_anchor_offset_m: 2.85
---

# 90001586 — Black, A. H. and Company, Building

531 Spruce St., Myrtle Point, Coos County, Oregon.

Status **finished**. GERS `728076b7-1a4d-422c-ba77-b20942e75151`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001586.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
