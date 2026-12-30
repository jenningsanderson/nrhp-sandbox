---
nrhp_ref: '79001410'
nrhp_refs_all:
- '79001410'
name: Detention Hospital
state: montana
county: Park
county_slug: park
city: Livingston
address: 325 E. Gallatin St.
gers_id: a9ba494a-7b85-498a-aae6-19277b2b126a
status: finished
publishable: true
held_reason: null
lon: -110.56142154285715
lat: 45.667164185714284
eave_height_m: 5.85
total_height_m: 8.49
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001410.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001410.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001410
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: Provisional/low-confidence Esri footprint is a diagonal hexagon 11.6x12.9m, not
    a T. Model is the text's fat T in a rotated local frame (main bar NE-SW, front stem+porch SE toward
    photo camera) sized to the footprint bbox; exact T orientation, stem width and porch extent are inferred.
    Porch/stem project to bbox edge.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001410.py
model_file: models/montana/park/models-by-gers/a9ba494a-7b85-498a-aae6-19277b2b126a.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.56142154285715
  lat: 45.667164185714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000bcbec579eea35bc07f9afffc63d54640991c2dbdeca35bc00245d1a865d546408c54cecdeda35bc0b93077d267d54640c17bfdffeea35bc03d43ddac66d54640cd29b7a3eea35bc08423edeb65d54640bba4202eefa35bc07f66b56565d54640bcbec579eea35bc07f9afffc63d54640
  bbox:
  - -110.5614734
  - 45.6671139
  - -110.5613244
  - 45.6672309
  index_anchor_offset_m: 2.62
---

# 79001410 — Detention Hospital

325 E. Gallatin St., Livingston, Park County, Montana.

Status **finished**. GERS `a9ba494a-7b85-498a-aae6-19277b2b126a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001410.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The house is a 2-story brick structure with a fat T-shaped plan and a gable at each end
- Double wythe walls are of common running bond, with headers every eighth course. Foundations appear to be concrete
- A 1-story porch, wood frame with concrete and window infill, projects at the front from a short arm of the T
- Above it, originally, was a balcony on the roof of the porch; a door opens onto it from an upper room. The balustrade has been removed
- One-overdone windows fill openings spanned by brick flat arches
- Raking cornices are thick, but simply molded

## Footprint mismatch

Provisional/low-confidence Esri footprint is a diagonal hexagon 11.6x12.9m, not a T. Model is the text's fat T in a rotated local frame (main bar NE-SW, front stem+porch SE toward photo camera) sized to the footprint bbox; exact T orientation, stem width and porch extent are inferred. Porch/stem project to bbox edge.

## Gaps

- Photo almost entirely tree-obscured; only gable end/upper window readable — facade fenestration inferred from text
- T orientation/dimensions inferred from diagonal provisional footprint
- Brick colour not stated; tone estimated from B/W photo
- Chimney inferred from stove heating in text; total height 8.49m is chimney cap, ridge 7.46m
- Balcony balustrade omitted per text (removed)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
