---
nrhp_ref: '88001291'
nrhp_refs_all:
- '88001291'
name: Conway House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 805 S. Fourth St.
gers_id: 627fb33c-fe35-4e9b-9a2c-fcb369228aa3
status: finished
publishable: true
held_reason: null
lon: -114.159602
lat: 46.2387825
eave_height_m: 4.93
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001291
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'L-shaped footprint 16.1x10.3m (NW notch) modeled as east main block + lower west
    wing. Orientation conflict: text gable parallel to 4th St + caption looking southwest imply east front/NS
    ridge, but footprint is EW-long and iteration-1 north-front render was mirror-reversed vs photo (porch/dormer/gable
    composition); front flipped south in iteration 2 to match photo+footprint, caption treated as am…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001291.py
model_file: models/montana/ravalli/models-by-gers/627fb33c-fe35-4e9b-9a2c-fcb369228aa3.gltf
index: models/montana/ravalli/index.yaml
---

# 88001291 — Conway House

805 S. Fourth St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `627fb33c-fe35-4e9b-9a2c-fcb369228aa3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001291.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This is a one and a half story log building
- Roof is gable over rectangular plan with gable running parallel to 4th Street
- There is a shed dormer with three double hung windows
- small gable, front porch roof is supported by 2 1/2 inch pipe columns
- A shed roof, one story bay projects on the south end of the house
- A rectangular brick chimney projects near the center of the gable

## Footprint mismatch

L-shaped footprint 16.1x10.3m (NW notch) modeled as east main block + lower west wing. Orientation conflict: text gable parallel to 4th St + caption looking southwest imply east front/NS ridge, but footprint is EW-long and iteration-1 north-front render was mirror-reversed vs photo (porch/dormer/gable composition); front flipped south in iteration 2 to match photo+footprint, caption treated as ambiguous/erroneous. Shed bay on south-east within footprint south edge.

## Gaps

- Photo tree obscures facade centre; bay count/window positions partly inferred
- Caption 'looking southwest' conflicts with footprint+photo composition; front modeled south (see footprintMismatch)
- Heights by 1.5-story proportion; Overture ML 4.93/manifest total 8.62 not used as ridge
- Log courses as horizontal-line material texture, not round-log geometry; strap hinges not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
