---
nrhp_ref: '00001520'
nrhp_refs_all:
- '00001520'
- '00001517'
name: Lorraine Apartments
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 218 East Third
gers_id: cf0642d3-33fc-4c93-9de4-891b887f9eb5
status: finished
publishable: true
held_reason: null
lon: -112.9518241
lat: 46.1298277
eave_height_m: 4.53
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001520
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM polygon is a merged L about 50x53m (west arm 17.8x42m plus
    south-east arm) containing neighbouring/garage masses. Lorraine sculpted as 16.3m (5-bay south edge
    of the L) x 21m deep (7 bays) at the SW corner; south and west walls lie on footprint edges, east
    and north walls are internal to the merged polygon. Do not use polygon area/centroid as the building.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001520.py
model_file: models/montana/deer_lodge/models-by-gers/cf0642d3-33fc-4c93-9de4-891b887f9eb5.gltf
index: models/montana/deer_lodge/index.yaml
---

# 00001520 — Lorraine Apartments

218 East Third, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `cf0642d3-33fc-4c93-9de4-891b887f9eb5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001520.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The two-story Lorraine Apartment Complex at 218 East Third is rectangular in design and is five bays wide and seven bays long
- Pressed brick composes the walls, and there is a concrete foundation with a daylight basement, giving the building a 3-story appearance
- This small entryway features a flat projecting cornice that is supported by scrolled brackets and shelters an original 15-light wood door
- The window units are predominantly original paired 1-light casement units, above which is a fixed transom light
- engaged balconies with original wood doors compose the central bays on each level of the east and west elevations
- The south facade reveals a flat parapet wall delineated by a wood-molded cornice

## Footprint mismatch

MAJOR: Overture/OSM polygon is a merged L about 50x53m (west arm 17.8x42m plus south-east arm) containing neighbouring/garage masses. Lorraine sculpted as 16.3m (5-bay south edge of the L) x 21m deep (7 bays) at the SW corner; south and west walls lie on footprint edges, east and north walls are internal to the merged polygon. Do not use polygon area/centroid as the building.

## Gaps

- Herringbone brick pattern represented as raised panel + diamond, not individual brick geometry
- Segmental arches approximated with shallow arch outlines
- Tall NE chimney modeled from Photo p.3 although text says no chimneys visible - flagged discrepancy
- Historic flat-roofed garage on northern lot perimeter (Photos pp.5,7) is a separate outbuilding and not modeled; north gable connector addition is modeled
- Height 9.3m parapet by photo proportion; Overture ML height 4.53m rejected as impossible for daylight basement + 2 floors + parapet

## Judge / review summary

_No judge/review summary recorded in index.yaml._
