---
nrhp_ref: '86002060'
nrhp_refs_all:
- '86002060'
name: Employee's Hotel and Garage
state: montana
county: Valley
county_slug: valley
city: Fort Peck
address: S. Missouri Ave.
gers_id: 4aa6289f-1448-4772-918c-23bc7c769203
status: finished
publishable: true
held_reason: null
lon: -106.44675526
lat: 48.00845534
eave_height_m: 3.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002060
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002060.py
model_file: models/montana/valley/models-by-gers/4aa6289f-1448-4772-918c-23bc7c769203.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.44675526
  lat: 48.00845534
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000aa9f92ce9b9c5ac0133b641415014840b1d52f229b9c5ac074f3e8a1110148400f739362919c5ac01940530a15014840093df60e929c5ac04d47a57d18014840aa9f92ce9b9c5ac0133b641415014840
  bbox:
  - -106.4470097
  - 48.0083506
  - -106.4463736
  - 48.0085599
  index_anchor_offset_m: 4.74
---

# 86002060 — Employee's Hotel and Garage

S. Missouri Ave., Fort Peck, Valley County, Montana.

Status **finished**. GERS `4aa6289f-1448-4772-918c-23bc7c769203`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002060.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The hotel is basically rectangular in shape
- The hotel is a two-story structure, built in the Swiss Chalet style
- The building has a hip roof with dormers and a gable entry on center with exposed timber construction
- construction materials included wood framing, horizontal siding, and exposed timbers. The roofing is composite
- A screened-in porch is located across the front of the hotel, facing the grass mall
- The gable entry extends over a circular drive-through, so that guests are protected from the weather

## Gaps

- FOOTPRINT FLAG: provisional/low match, Microsoft ML only; single 45.8x12.0m rectangle modeled as the hotel. The 34-bay flat-roof garage (separate, behind/east, photo p.7) is not in this footprint and is not modeled -- coordinator to confirm footprint is hotel not garage.
- Screened porch and drive-through entry gable project SSE beyond footprint as photographed; front-side assignment (SSE long side) inferred from mall/drive photos, cardinal orientation of mall not in text.
- ML height 3.40m rejected; heights/dormer count inferred from photos. Dark brown siding from text stain + B/W tone; shutters light per photos.
- Exterior stair/balcony (p.1, WSW end) simplified; screen mesh shown as dark panels with rails.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
