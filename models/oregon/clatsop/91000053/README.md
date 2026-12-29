---
nrhp_ref: '91000053'
nrhp_refs_all:
- '91000053'
name: Union Fishermen's Cooperative Packing Company Alderbrook Station
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 4900 Ash St.
gers_id: 63c93b01-b722-4e89-95d7-3f58f3127e94
status: held
publishable: false
held_reason: 'merged footprint: 3 contributing buildings (netshed+boathouse/shop+cabin/pier) in one Overture
  polygon'
lon: -123.7825473
lat: 46.1967987
eave_height_m: 9.7
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000053
  review: pipeline/manual-review/91000053-REVIEW.md
quality:
  verdict: held
  held_reason: 'merged footprint: 3 contributing buildings (netshed+boathouse/shop+cabin/pier) in one
    Overture polygon'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint 909m2 L-shape vs netshed documented 18x30m; south leg is separate contributing
    mass
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **HELD — merged footprint (3 contributing buildings in one
    polygon) | Verdict: **HELD preserved — merged footprint (3 contributing buildings in one polygon)
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000053.py
model_file: models/oregon/clatsop/models-by-gers/63c93b01-b722-4e89-95d7-3f58f3127e94.gltf
index: models/oregon/clatsop/index.yaml
---

# 91000053 — Union Fishermen's Cooperative Packing Company Alderbrook Station

4900 Ash St., Astoria, Clatsop County, Oregon.

Status **held** — held: merged footprint: 3 contributing buildings (netshed+boathouse/shop+cabin/pier) in one Overture polygon. GERS `63c93b01-b722-4e89-95d7-3f58f3127e94`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000053.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 909m2 L-shape vs netshed documented 18x30m; south leg is separate contributing mass

## Gaps

- HELD: Overture footprint L merges netshed + machine shop + cabin/pier (3 contributing buildings in one polygon); modelled as distinct masses but not publishable as single building
- Boat-lift (20x33ft, NW corner) and pier/net-rack extent not separately massed; cabin additions simplified

## Judge / review summary

Review verdicts: Verdict: **HELD — merged footprint (3 contributing buildings in one polygon) | Verdict: **HELD preserved — merged footprint (3 contributing buildings in one polygon) independentReview: recorded (separate agent)
