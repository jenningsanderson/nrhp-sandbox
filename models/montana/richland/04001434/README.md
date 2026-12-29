---
nrhp_ref: '04001434'
nrhp_refs_all:
- '04001434'
name: Burgess Garage
state: montana
county: Richland
county_slug: richland
city: Lambert
address: Corner of 3rd and Main
gers_id: 303ded1e-bba8-417c-8aa4-0f72e4b73fea
status: finished
publishable: true
held_reason: null
lon: -104.6214875
lat: 47.6838455
eave_height_m: 5.0
total_height_m: 5.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001434
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: ML footprint rectangle 15.7x14.4m used as-is and fits photo proportions
    (near-square garage); SE angled door/ramp project slightly beyond the rectangle corner as in photo
    p.1.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/04001434.py
model_file: models/montana/richland/models-by-gers/303ded1e-bba8-417c-8aa4-0f72e4b73fea.gltf
index: models/montana/richland/index.yaml
---

# 04001434 — Burgess Garage

Corner of 3rd and Main, Lambert, Richland County, Montana.

Status **finished**. GERS `303ded1e-bba8-417c-8aa4-0f72e4b73fea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001434.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- balloon-framed, single story structure with stucco exterior
- exterior passage door situated in the southeast corner is framed at a forty-five degree angle to the rest of the structure and covered with a cantilevered roof
- Two thirty-six-inch double-hung windows are now in place where the sliding door was
- south exposure has three vintage twenty-four-inch single-hung, four-light, mullioned windows
- single nine-by-twelve foot sliding garage door suspended by steel tracks is located in the southwest corner
- west exposure has two sixteen-inch single-hung windows set off-center near the apex, and the north exposure has four more

## Footprint mismatch

Minor: ML footprint rectangle 15.7x14.4m used as-is and fits photo proportions (near-square garage); SE angled door/ramp project slightly beyond the rectangle corner as in photo p.1.

## Gaps

- Heights by photo proportion (eave 3.75, ridge 5.05, false-front parapet 5.45); manifest 5.0/5.0 was area-default with no Overture height.
- Sign lettering not modeled (geometry panel only, no photo textures).
- Small roof stack attribution uncertain (photos p.3/p.9, may be neighbouring building).
- North elevation window positions from text count only; photo p.11 shows one.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
