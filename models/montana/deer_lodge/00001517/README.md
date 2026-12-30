---
nrhp_ref: '00001517'
nrhp_refs_all:
- '00001520'
- '00001517'
name: Granite Apartments
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 214 E. Third St.
gers_id: cf0642d3-33fc-4c93-9de4-891b887f9eb5
status: finished
publishable: true
held_reason: null
lon: -112.95178758888889
lat: 46.12979036666667
eave_height_m: 4.53
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001517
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
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001517.py
model_file: models/montana/deer_lodge/models-by-gers/cf0642d3-33fc-4c93-9de4-891b887f9eb5.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95178758888889
  lat: 46.12979036666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 010300000001000000090000008225b26aeb3c5cc0a0426447991047400adbaa7feb3c5cc09a852cc198104740f682aa2ce53c5cc036f405e396104740a342d02ce43c5cc0bbbf304f9d1047407c821f30ea3c5cc0afdd2c149f104740fabda838e93c5cc0f3b9c95ea51047400aa760e8ec3c5cc09f2b007ca610474056f6b8caee3c5cc0db40704b9a1047408225b26aeb3c5cc0a042644799104740
  bbox:
  - -112.9520747
  - 46.1296047
  - -112.9514267
  - 46.1300807
  index_anchor_offset_m: 5.0
---

# 00001517 — Granite Apartments

214 E. Third St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `cf0642d3-33fc-4c93-9de4-891b887f9eb5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001517.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story Granite Apartments at 214 East Third is rectangular in design, and is three bays wide and four bays long
- Pressed brick composes the walls, and there is a concrete foundation with a partial basement
- Brick pilasters with corbeled brick caps outline the bays
- detailed brick cornice, brick belt courses, and brick sills
- Two interior and one exterior brick chimneys also appear
- south facade of the building features an engaged entry on the first level of the bay

## Footprint mismatch

MAJOR: Overture/OSM polygon is a merged L about 50x53m (west arm 17.8x42m plus south-east arm) containing neighbouring/garage masses. Lorraine sculpted as 16.3m (5-bay south edge of the L) x 21m deep (7 bays) at the SW corner; south and west walls lie on footprint edges, east and north walls are internal to the merged polygon. Do not use polygon area/centroid as the building.

## Gaps

- FOOTPRINT MISMATCH (major): matched Overture/OSM w1333151069 polygon ~50x53 m / 1,401 m2, irregular, associated place Southwest Montana Community Health Center; not this rectangular block. Model built at documented form, photo-proportioned 22.5x13.5 m, centered at origin; must not be map-placed on that footprint/centroid until coordinator rematches to the actual Granite Apartments footprint at 214 E. Third St.
- No dimensions in text; 22.5x13.5 m plan and 7.6 m parapet inferred from 3-bay/4-bay counts, 8 units and photo proportions (door/window scale); ML height 4.53 m rejected as incompatible with 2 stories.
- Brick color from B/W photos + 'pressed brick' only (mid red-brown assumed); awning dark canvas as photographed.
- Rear frame stair/balcony simplified; skylight positions inferred; removed rear garage/storage shed not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
