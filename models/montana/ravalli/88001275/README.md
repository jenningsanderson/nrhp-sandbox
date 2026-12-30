---
nrhp_ref: '88001275'
nrhp_refs_all:
- '88001275'
name: Trosdahl, Erick, House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 206 S. Seventh St.
gers_id: 695f95b0-5fab-4015-a2bc-786771674dce
status: finished
publishable: true
held_reason: null
lon: -114.16408845714285
lat: 46.24510731428571
eave_height_m: 4.38
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001275
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001275.py
model_file: models/montana/ravalli/models-by-gers/695f95b0-5fab-4015-a2bc-786771674dce.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.16408845714285
  lat: 46.24510731428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000029a787b2818a5cc05755d405611f4740eda5df74818a5cc0dc87179f5d1f4740548b2da97f8a5cc0e2e82add5d1f4740833ddcc47f8a5cc023a46e675f1f4740ad1b4a487f8a5cc0c39b35785f1f4740ee0ad8697f8a5cc0feadae54611f474029a787b2818a5cc05755d405611f4740
  bbox:
  - -114.1641661
  - 46.2450446
  - -114.1640187
  - 46.2451578
  index_anchor_offset_m: 1.95
---

# 88001275 — Trosdahl, Erick, House

206 S. Seventh St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `695f95b0-5fab-4015-a2bc-786771674dce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001275.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one and one-half story, wood frame residence resting on a rubble stone foundation
- porch is full front width and wraps around to the south
- two angle bay windows: one in front facing 7th Street and one facing south
- gable ends are finished with imbricated wood shingles
- shed roof dormer added to the south cross angle bay
- corbeled brick chimney projecting from the center part of the house

## Gaps

- Contributing barn/carriage house (photo p.3) is a separate building not in this footprint, not modeled.
- Eave/ridge inferred; ML height 4.38m below ridge.
- Wall hue not stated, B/W photo: pale warm grey inferred.
- Front gable vent modeled as full disc, photo shows semicircular vent; scroll/bracket detail simplified to capital blocks.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
