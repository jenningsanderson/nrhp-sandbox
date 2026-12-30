---
nrhp_ref: '91000731'
nrhp_refs_all:
- '91000731'
name: Clark, Jennie, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 423 Pine St.
gers_id: 81b9c512-9e65-4a60-9104-1026795f628f
status: finished
publishable: true
held_reason: null
lon: -114.09012531538461
lat: 46.50700178461538
eave_height_m: 4.35
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000731
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: footprint main block and west rear extension fit, but its east porch protrusion
    is centered (y -3.2..3.0) whereas both photos and ''entry right of center'' place the porch in the
    north half of the east facade; porch sculpted at y 0.8..6.2, slightly north of the polygon protrusion.
    Contributing garage/shed are outside this footprint and not modeled.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000731.py
model_file: models/montana/ravalli/models-by-gers/81b9c512-9e65-4a60-9104-1026795f628f.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09012531538461
  lat: 46.50700178461538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000d0000009046aa94c3855cc078cebb56e7404740481b47acc5855cc08a0b9b5ce7404740719af4adc5855cc00df0ee12e6404740bea7cd93c6855cc0cc2e7315e64047407de65196c6855cc0e4486760e4404740f4eed984c5855cc0260ae35de44047401e6e8786c5855cc04a141049e3404740d70c1588c3855cc038d73043e3404740ae8d6786c3855cc0914a0c5de44047404f290a4fc3855cc0914a0c5de4404740c68a1a4cc3855cc00d1e0137e6404740ef65ec95c3855cc0a2ddd737e64047409046aa94c3855cc078cebb56e7404740
  bbox:
  - -114.0902458
  - 46.5069355
  - -114.090045
  - 46.5070606
  index_anchor_offset_m: 1.69
---

# 91000731 — Clark, Jennie, House

423 Pine St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `81b9c512-9e65-4a60-9104-1026795f628f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000731.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Craftsman style bungalow that is oriented parallel to the street with a front-facing porch that projects approximately 3 feet and is covered by a gently pitched gable roof
- The roof features exposed rafter tails and decorative support brackets
- porch roof is supported by square posts set on cobble stone piers
- front entry protected by the porch is located right of center
- bands of clapboard and shingle siding
- square butt shingles in the gable ends

## Footprint mismatch

Minor: footprint main block and west rear extension fit, but its east porch protrusion is centered (y -3.2..3.0) whereas both photos and 'entry right of center' place the porch in the north half of the east facade; porch sculpted at y 0.8..6.2, slightly north of the polygon protrusion. Contributing garage/shed are outside this footprint and not modeled.

## Gaps

- Contributing garage (SW) and shed (NW) not modeled: separate outbuildings outside house footprint.
- Porch position: photos show north-half porch, footprint protrusion is centered (see footprintMismatch); siding bands approximated, colors from B/W photos (light walls/dark gables/basement).
- Rear extension split into two hip volumes per text; footprint merges them.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
