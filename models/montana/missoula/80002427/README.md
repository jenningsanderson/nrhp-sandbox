---
nrhp_ref: '80002427'
nrhp_refs_all:
- '80002427'
name: Gibson, A. J., House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 402 S. 2nd St.
gers_id: 47c20818-b591-4e51-9605-8ea409d86725
status: finished
publishable: true
held_reason: null
lon: -114.0284518
lat: 46.85992056
eave_height_m: 4.67
total_height_m: 8.34
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002427.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002427.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002427
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Moderate: ML footprint is a 7.1x9.8m rectangle, provisional/low-confidence join,
    treated as main block only. Porch (full front width), polygonal east bay, east/west gables and NW
    sunroom extend beyond it to ~10.6m wide x 12.3m deep by photo proportion. Front taken as south, inferred
    from text (back porch at northwest corner, bay on eastern face, dormer/chimney east); orientation
    not confirmed by…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002427.py
model_file: models/montana/missoula/models-by-gers/47c20818-b591-4e51-9605-8ea409d86725.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.0284518
  lat: 46.85992056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000011363cbdd2815cc015a930b6106e4740f4f4b63ed1815cc05165bdbd106e4740c5701a47d1815cc0f0f4ef9f136e4740175234c5d2815cc0b4386398136e474011363cbdd2815cc015a930b6106e4740
  bbox:
  - -114.0284894
  - 46.859885
  - -114.0283963
  - 46.8599739
  index_anchor_offset_m: 1.19
---

# 80002427 — Gibson, A. J., House

402 S. 2nd St., Missoula, Missoula County, Montana.

Status **finished**. GERS `47c20818-b591-4e51-9605-8ea409d86725`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002427.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- converted into one and one half story prairie bungalow style home
- Gibson added front rooms, three gables, a new exterior river cobble chimney, and a porch which stretches the complete front width
- wood frame building with white beveled siding, upon a field stone foundation
- roof is shingled in wood, stained an antique green
- overhanging front gable has four windows; the western gable has two windows; both are stuccoed, with structural members exposed
- eastern gable over the bay has two large windows and smaller windows on the side

## Footprint mismatch

Moderate: ML footprint is a 7.1x9.8m rectangle, provisional/low-confidence join, treated as main block only. Porch (full front width), polygonal east bay, east/west gables and NW sunroom extend beyond it to ~10.6m wide x 12.3m deep by photo proportion. Front taken as south, inferred from text (back porch at northwest corner, bay on eastern face, dormer/chimney east); orientation not confirmed by footprint alone.

## Gaps

- Footprint is ML rectangle (provisional join); porch/bay/sunroom extend beyond it - see footprintMismatch. Overall dims photo-estimated, no dims in nomination.
- Front orientation (south) inferred from text compass references, not independently verified.
- Cross-gable roof intersections simplified (three gables + main ridge + shed dormer as intersecting solids).
- NW sunroom modeled 2-story per text; photo p.5 shows it lower/less tower-like than render.
- Cobble texture represented by dark stone color only; stucco gables same white as siding.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
