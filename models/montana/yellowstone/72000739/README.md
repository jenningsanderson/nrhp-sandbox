---
nrhp_ref: '72000739'
nrhp_refs_all:
- '72000739'
name: Billings Chamber of Commerce Building
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 303 N. 27th St.
gers_id: 7632e116-27ea-4eed-ae35-32ca3b6248d6
status: finished
publishable: true
held_reason: null
lon: -108.5060963
lat: 45.7848053
eave_height_m: 12.67
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000739
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Merged polygon: main block 28.5x18.3m (u-14..14.5, v-11.4..6.9) + NW rear wing
    (modeled lower, from footprint + photo background) + NE protrusion u14.5..18.3 not modeled (adjacent/merged
    building). Chamfered SW entry corner is evidence form; footprint corner is stepped/notched there.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/72000739.py
model_file: models/montana/yellowstone/models-by-gers/7632e116-27ea-4eed-ae35-32ca3b6248d6.gltf
index: models/montana/yellowstone/index.yaml
---

# 72000739 — Billings Chamber of Commerce Building

303 N. 27th St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `7632e116-27ea-4eed-ae35-32ca3b6248d6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72000739.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- building is of the Italian Renaissance Revival style
- three stories high and is of brick bearing wall construction
- Sandstone excavated from the Heffner quarry is used for the foundation
- entry is decorated by a round stone arch which springs from a stone pedestal, supported by ornate scroll-like brackets
- Dominating the front facade are the giant order columns and the Renaissance roof cornice and balcony

## Footprint mismatch

Merged polygon: main block 28.5x18.3m (u-14..14.5, v-11.4..6.9) + NW rear wing (modeled lower, from footprint + photo background) + NE protrusion u14.5..18.3 not modeled (adjacent/merged building). Chamfered SW entry corner is evidence form; footprint corner is stepped/notched there.

## Gaps

- NE footprint protrusion not modeled - likely adjacent/merged building, verify
- NW rear wing height/fenestration inferred from footprint + photo background glimpse
- Column bay count (5 front / 3 SW) counted through trees in single photo - approximate
- Total 13.6m includes chimney; parapet/cornice top 12.67m = Overture height kept. Rear/NE windows inferred regular

## Judge / review summary

_No judge/review summary recorded in index.yaml._
