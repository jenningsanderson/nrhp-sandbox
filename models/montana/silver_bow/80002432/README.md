---
nrhp_ref: '80002432'
nrhp_refs_all:
- '80002432'
name: Big Hole Pumpstation
state: montana
county: Silver Bow
county_slug: silver_bow
city: Divide
address: MT 43
gers_id: 39b10b9c-9978-4fa3-a2c5-1cfaf5015a11
status: finished
publishable: true
held_reason: null
lon: -112.7878931
lat: 45.7640845
eave_height_m: 7.55
total_height_m: 45.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002432.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002432.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002432
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Overture/OSM footprint is an irregular concave 48.9x52.1m polygon, likely merging
    pump hall + boiler/addition wings (and possibly yard structures); used as massing outline with fenestration
    only where photos support it. Building-vs-wing split not readable in distant photos.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002432.py
model_file: models/montana/silver_bow/models-by-gers/39b10b9c-9978-4fa3-a2c5-1cfaf5015a11.gltf
index: models/montana/silver_bow/index.yaml
---

# 80002432 — Big Hole Pumpstation

MT 43, Divide, Silver Bow County, Montana.

Status **finished**. GERS `39b10b9c-9978-4fa3-a2c5-1cfaf5015a11`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002432.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- pumping station is a large brick building with a concrete foundation
- original section of the station was completed in 1899; the equally large addition was finished in 1906
- 150 foot riveted steel smokestack was erected in 1899
- coal ramp was built onto the back of the building
- fire siren was installed on top of the station in 1935

## Footprint mismatch

Overture/OSM footprint is an irregular concave 48.9x52.1m polygon, likely merging pump hall + boiler/addition wings (and possibly yard structures); used as massing outline with fenestration only where photos support it. Building-vs-wing split not readable in distant photos.

## Gaps

- Section 7 gives almost no architectural detail; fenestration rhythm inferred from distant Photos pp.1,3,5
- Employee houses, boarding house, hose house, garage, dam/settling basin are separate nomination resources, not modeled
- Roof monitor count/placement approximate from photo p.5
- Stack position at east end from photos; exact base location inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
