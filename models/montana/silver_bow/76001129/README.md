---
nrhp_ref: '76001129'
nrhp_refs_all:
- '76001129'
name: Wheeler, Burton K., House
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 1232 E. 2nd St.
gers_id: 0c604f4c-54bb-4439-ac71-a68910825b25
status: finished
publishable: true
held_reason: null
lon: -112.52129768
lat: 46.00552118
eave_height_m: 5.0
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001129
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: OSM rectangle 10.5x14.1m incl. recessed porches used as-is; depth greater
    than generally-square text implies, so roof pitch is shallower than photo. Slight footprint skew (<0.2m)
    ignored.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/76001129.py
model_file: models/montana/silver_bow/models-by-gers/0c604f4c-54bb-4439-ac71-a68910825b25.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.52129768
  lat: 46.00552118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000005a0b58175c215cc091a22996b600474065f558445e215cc043a9bd88b6004740e25b58375e215cc075f74a6ab2004740d771570a5c215cc0c2f0b677b20047405a0b58175c215cc091a22996b6004740
  bbox:
  - -112.5213786
  - 46.0054448
  - -112.5212427
  - 46.0055721
  index_anchor_offset_m: 1.73
---

# 76001129 — Wheeler, Burton K., House

1232 E. 2nd St., Butte, Silver Bow County, Montana.

Status **finished**. GERS `0c604f4c-54bb-4439-ac71-a68910825b25`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001129.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2-story, gable-roofed, brick and wood-shingle house
- First-story exterior walls of the generally square-shaped structure are brick, and upper-level walls are frame and covered by wood shingles
- The house faces north, has an east-west roof ridge
- rafters are exposed at the front and rear
- A large, gabled dormer adorns each roof slope
- single, brick exterior chimney stands at the rear of the house and pierces both the main roof and the dormer roof

## Footprint mismatch

Minor: OSM rectangle 10.5x14.1m incl. recessed porches used as-is; depth greater than generally-square text implies, so roof pitch is shallower than photo. Slight footprint skew (<0.2m) ignored.

## Gaps

- No Overture height; eave 4.35m/ridge 7.3m/dormer peak 8.25m/chimney pot 9.1m by photo proportion
- Blue-painted brick colour from 1976 text; current colour unverified
- Side (east/west) windows inferred regular; neighbours close on both sides in photo
- Footprint depth 14.1m vs generally square text - modeled as-is, roof pitch shallower than photo slope suggests

## Judge / review summary

_No judge/review summary recorded in index.yaml._
