---
nrhp_ref: 01000308
nrhp_refs_all:
- 01000308
name: Matt's Place Drive-In
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 2339 Placer St.
gers_id: 3b83f317-b691-433e-996b-201cbf5e5225
status: finished
publishable: true
held_reason: null
lon: -112.5383743
lat: 45.9898397
eave_height_m: 5.0
total_height_m: 10.34
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000308
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/01000308.py
model_file: models/montana/silver_bow/models-by-gers/3b83f317-b691-433e-996b-201cbf5e5225.gltf
index: models/montana/silver_bow/index.yaml
---

# 01000308 — Matt's Place Drive-In

2339 Placer St., Butte, Silver Bow County, Montana.

Status **finished**. GERS `3b83f317-b691-433e-996b-201cbf5e5225`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000308.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2-story vernacular building with Craftsman-style detailing
- property is oriented north and south along Rowe Road and faces east onto the street
- Intersecting gable roofs cover an irregular plan
- eaves are partially supported by exposed rafters and knee brackets at the gable-ends
- first story of the wood frame building is veneered with stucco
- six-pointed star lit by white, blue, and red light bulbs atop a rectangular board

## Gaps

- Heights by photo proportion; manifest total 6.97m area-default too low for ridge+star
- All sign/menu lettering omitted (boards only)
- Non-contributing c.1950 garage south not in footprint, not modeled
- Roof intersections are overlapping gable volumes, not valley-trimmed; vent count reduced to 3 of 6 in text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
