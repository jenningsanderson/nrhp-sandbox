---
nrhp_ref: '91000741'
nrhp_refs_all:
- '91000741'
name: Young, Benjamin, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 523 Main St.
gers_id: fb260a76-7009-45cb-aa25-0953c36abea9
status: finished
publishable: true
held_reason: null
lon: -114.09347776
lat: 46.50509466
eave_height_m: 4.94
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000741
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM rectangle 14.2x9.5m fits the expanded west-wing house (T plan filled
    to rectangle per text); east porch, south bay, enclosed shed porch and SW wrap porch project beyond
    the footprint. Principal facade is the east short end onto Main St per text/photo, not the longest
    edge. Contributing outbuildings not in footprint/modeled.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000741.py
model_file: models/montana/ravalli/models-by-gers/fb260a76-7009-45cb-aa25-0953c36abea9.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09347776
  lat: 46.50509466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000004a969350fa855cc00966f107a8404740de32f158fd855cc080de0a17a840474019ef7d60fd855cc0e781d94ea540474086522058fa855cc07009c03fa54047404a969350fa855cc00966f107a8404740
  bbox:
  - -114.0935899
  - 46.505043
  - -114.093403
  - 46.5051297
  index_anchor_offset_m: 1.71
---

# 91000741 — Young, Benjamin, House

523 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `fb260a76-7009-45cb-aa25-0953c36abea9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000741.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-and-one-half story, wood-framed, cross-gabled, Carpenter Gothic cottage
- Gable ends are pedimented and set above a plain cornice which belts the house at the roof line
- cut-out vergeboard ornamentation in the gable peaks, decorative shingle cladding and hip knobs at the ridge lines
- The principal facade faces east onto Main Street
- single-story open porch spans the center two-thirds of the facade ... hipped roof supported by four turned porch posts with scroll brackets
- south elevation, the front gable end terminates in a large, central bay window

## Footprint mismatch

Minor: OSM rectangle 14.2x9.5m fits the expanded west-wing house (T plan filled to rectangle per text); east porch, south bay, enclosed shed porch and SW wrap porch project beyond the footprint. Principal facade is the east short end onto Main St per text/photo, not the longest edge. Contributing outbuildings not in footprint/modeled.

## Gaps

- Eave 3.6 by photo proportion; Overture ML height 4.94 is neither eave nor ridge (manifest total 7.01 kept as ridge)
- North cross-gable form inferred from text (front gable casement); photo p.1 shows south cross gable clearly
- Enclosed shed porch south position approximate from text
- Contributing outbuildings (root house, root cellar, garage) not modeled - house only
- Vergeboard cut-out pattern simplified to trim strips + drops

## Judge / review summary

_No judge/review summary recorded in index.yaml._
