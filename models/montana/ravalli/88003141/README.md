---
nrhp_ref: '88003141'
nrhp_refs_all:
- '88003141'
name: Popham Ranch
state: montana
county: Ravalli
county_slug: ravalli
city: Corvallis
address: 460 N.E. Popham Ln.
gers_id: 4872de5f-e292-4f41-b440-141a7929b95f
status: finished
publishable: true
held_reason: null
lon: -114.09218252000001
lat: 46.34577854
eave_height_m: 2.27
total_height_m: 4.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003141
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Complex/identity flag: nomination is a 12-resource farmstead (9 contributing, 3
    noncontributing); Overture footprint 7.42x6.54m is one small building only. Identity inferred as Building
    #6 Garage (1935, 22x22ft=6.7x6.7m two-bay gable garage) by dimensions + position east of main house
    cluster; alternatives (root cellar 14x16ft, laborer''s 24x14ft NE corner, granary/houses/barns) rejected
    on size/l…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88003141.py
model_file: models/montana/ravalli/models-by-gers/4872de5f-e292-4f41-b440-141a7929b95f.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09218252000001
  lat: 46.34577854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000dee11bafe5855cc0ae31433e432c4740e3f7db43e7855cc06c70c740432c474042171e45e7855cc03e682c50412c47403d015eb0e5855cc07f29a84d412c4740dee11bafe5855cc0ae31433e432c4740
  bbox:
  - -114.0922406
  - 46.3457429
  - -114.0921438
  - 46.3458024
  index_anchor_offset_m: 0.98
---

# 88003141 — Popham Ranch

460 N.E. Popham Ln., Corvallis, Ravalli County, Montana.

Status **finished**. GERS `4872de5f-e292-4f41-b440-141a7929b95f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88003141.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- All of the buildings are of whip sawn or milled wood construction, painted white and clustered
- two bay, gable roofed garage is of frame construction, sheathed in drop siding with corner boards
- Two overhead wooden panelled doors provide access to each bay
- The building measures 22' x 22'.
- earth-bermed, concretewalled root cellar measures 14' x 16' and is located immediately to the northeast of the second residence
- Located at the northeastern corner of the farmstead, this small wood frame residence

## Footprint mismatch

Complex/identity flag: nomination is a 12-resource farmstead (9 contributing, 3 noncontributing); Overture footprint 7.42x6.54m is one small building only. Identity inferred as Building #6 Garage (1935, 22x22ft=6.7x6.7m two-bay gable garage) by dimensions + position east of main house cluster; alternatives (root cellar 14x16ft, laborer's 24x14ft NE corner, granary/houses/barns) rejected on size/location. Other contributing buildings NOT modeled. If identity is wrong, form is still the evidence garage form on the matched footprint.

## Gaps

- Matched-building identity inferred (Building #6 Garage), not confirmed by name/address in footprint; complex of 12 resources, only matched building modeled.
- No photograph of Building #6 in Photos PDF (pp.1-28 viewed: overview, second/first/third residences, root cellar, granary, machine shed, garage/shop #7, horse barn, laborer's); overview p.1 too distant to identify garage.
- Door facade and gable orientation not stated: doors placed on south gable end, ridge N-S, labelled inference.
- No side windows/pedestrian door stated, none invented; eave 2.55m/ridge 4.15m estimated (Overture ML 2.27m).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
