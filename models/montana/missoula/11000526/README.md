---
nrhp_ref: '11000526'
nrhp_refs_all:
- '11000526'
name: Target Range Elementary School
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 4095 South Ave. W.
gers_id: 7dbba0c0-65ee-4615-a3b5-e0e0f9047a34
status: finished
publishable: true
held_reason: null
lon: -114.080854
lat: 46.8480974
eave_height_m: 4.36
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000526.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000526.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000526
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint 161x83m is the whole modern school complex incl. 1992
    school, not the historic building (~18x16m: 1907 25x45ft + 1949 brick 36x30ft + additions). Sculpted
    evidence form only, centred on footprint centroid; placement within complex unverified from footprint
    alone.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/11000526.py
model_file: models/montana/missoula/models-by-gers/7dbba0c0-65ee-4615-a3b5-e0e0f9047a34.gltf
index: models/montana/missoula/index.yaml
---

# 11000526 — Target Range Elementary School

4095 South Ave. W., Missoula, Missoula County, Montana.

Status **finished**. GERS `7dbba0c0-65ee-4615-a3b5-e0e0f9047a34`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000526.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- constructed in 1907 as a wooden, front-gabled two-room schoolhouse
- original two-room section is wood frame and measures 25 feet by 45 feet and the attached brick addition measures 35 feet by 30 feet
- square bell tower is elevated above the ridgeline on a tapered pedestal, and is enclosed with wood vents and capped with an overhanging pyramidal roof and tall metal lightening rod
- walls are sided with horizontal wood drop siding ... all painted white
- brick addition, completed in 1949, measures 36 feet by 30 feet and is attached to the west elevation
- front-facing gable roof is clad with green asphalt shingles and decorative stickwork adorns the peak

## Footprint mismatch

MAJOR: Overture footprint 161x83m is the whole modern school complex incl. 1992 school, not the historic building (~18x16m: 1907 25x45ft + 1949 brick 36x30ft + additions). Sculpted evidence form only, centred on footprint centroid; placement within complex unverified from footprint alone.

## Gaps

- Photos PDF Unknown Asset placeholder, but Text PDF contains photo set (pp.63-85 viewed) + full Section 7 read
- MAJOR footprint mismatch (see footprintMismatch); model centred on modern-complex centroid, true historic position is west portion - coordinator must reposition
- Heights estimated (1907 eave 4.1/ridge 6.9; brick eave 5.7/hip 7.5; bell cap 9.6/rod 10.4); no text heights
- White siding is trim-material overlay on brick wall material (4-material limit); stickwork simplified to vent + vertical rays

## Judge / review summary

_No judge/review summary recorded in index.yaml._
