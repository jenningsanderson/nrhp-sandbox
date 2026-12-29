---
nrhp_ref: '91000755'
nrhp_refs_all:
- '91000755'
name: McFarlane House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 200 College St.
gers_id: 8615ab23-7b97-4b57-b3f9-f232f6babed3
status: finished
publishable: true
held_reason: null
lon: -114.0901548
lat: 46.5107323
eave_height_m: 5.09
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000755
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM outline west front 9.97m, main depth ~8.2m with SE protrusion to ~11.2m
    (hip addition) and NE shed step; model follows it, ell recess is porch-filled as photographed.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000755.py
model_file: models/montana/ravalli/models-by-gers/8615ab23-7b97-4b57-b3f9-f232f6babed3.gltf
index: models/montana/ravalli/index.yaml
---

# 91000755 — McFarlane House

200 College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `8615ab23-7b97-4b57-b3f9-f232f6babed3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000755.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, ell-shaped vernacular residence with intersecting gabled roofs
- main entrance to the house faces College Street to the west and is located in the recessed ell portion
- small porch, supported by turned posts covers the entry
- decorative diamond cut shingles in the gabled ends
- wide, projecting water table, corner boards with suggestive capitals
- wide frieze that runs beneath the enclosed eaves

## Footprint mismatch

Minor: OSM outline west front 9.97m, main depth ~8.2m with SE protrusion to ~11.2m (hip addition) and NE shed step; model follows it, ell recess is porch-filled as photographed.

## Gaps

- Wing north/south assignment reconciled from p.1 (camera SW) + p.3 (east/north) + SE/NE addition locations; text 'south-facing gabled wing' wording remains ambiguous
- Rear addition fenestration partly inferred; vestibule simplified
- Colors inferred from B/W photos (pale clapboard)
- Modern noncontributing garage east excluded

## Judge / review summary

_No judge/review summary recorded in index.yaml._
