---
nrhp_ref: '82003179'
nrhp_refs_all:
- '82003179'
name: Peoples' Congregational Church
state: montana
county: Richland
county_slug: richland
city: Sidney
address: 203 2nd Ave., SW
gers_id: 2c7b816a-7c99-41ed-8655-fcec58b25c17
status: finished
publishable: true
held_reason: null
lon: -104.159685
lat: 47.7146466
eave_height_m: 3.16
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003179
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Major: ML footprint rotated rectangle 23.0x8.6m vs nomination approx. 40x70ft (12.2x21.3m).
    Anchored to NE edge/NW front corner; width widened SW to 12.2m per text, extending beyond ML polygon;
    nave 19.5m + 3.2m entry projection.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003179.py
model_file: models/montana/richland/models-by-gers/2c7b816a-7c99-41ed-8655-fcec58b25c17.gltf
index: models/montana/richland/index.yaml
anchor:
  lon: -104.159685
  lat: 47.7146466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000001a6f2bbd360a5ac0289b728577db4740614f3bfc350a5ac0f1f109d979db47403bc3d4963a0a5ac07f164b917cdb4740f3e2c4573b0a5ac0b6bfb33d7adb47401a6f2bbd360a5ac0289b728577db4740
  bbox:
  - -104.159872
  - 47.714585
  - -104.159545
  - 47.714739
  index_anchor_offset_m: 2.45
---

# 82003179 — Peoples' Congregational Church

203 2nd Ave., SW, Sidney, Richland County, Montana.

Status **finished**. GERS `2c7b816a-7c99-41ed-8655-fcec58b25c17`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003179.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Basically rectangular in plan with an engaged square Norman tower, the approximate overall dimensions of the church are 40'x70'
- sided with white clapboard
- return gable ends and the covered corners
- paired stain glass windows with stain glass arched transoms
- construction of the gable roofed enclosure over the stairway of the main entrance in 1951
- a classical portico frames the double doorway

## Footprint mismatch

Major: ML footprint rotated rectangle 23.0x8.6m vs nomination approx. 40x70ft (12.2x21.3m). Anchored to NE edge/NW front corner; width widened SW to 12.2m per text, extending beyond ML polygon; nave 19.5m + 3.2m entry projection.

## Gaps

- SW side/rear fenestration inferred from NE side + text; interior photos not modeled
- Heights by photo proportion; Overture ML height 3.16m/manifest total 7.88m rejected as too low for daylight basement+sanctuary+tower
- Stained glass rendered as dark geometry, no color/pattern; arcaded parapet piers simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml._
