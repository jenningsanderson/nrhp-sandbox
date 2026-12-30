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
lon: -114.09011671818183
lat: 46.510724554545455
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
anchor:
  lon: -114.09011671818183
  lat: 46.510724554545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b00000025bec925c4855cc051f4c0c7604147400083eedcc5855cc057b1f84d6141474059277854c6855cc0b821c66b5e4147401fe7ec53c4855cc00030e8ce5d41474019cbf44bc4855cc0b8978fff5d414740d7964bf4c3855cc01da5b7e45d414740316c83c9c3855cc0d520cced5e414740a23bd22ac4855cc02f52280b5f414740cb7564f6c3855cc004711e4e60414740fb552536c4855cc064a769616041474025bec925c4855cc051f4c0c760414740
  bbox:
  - -114.0902301
  - 46.5106753
  - -114.0900749
  - 46.510782
  index_anchor_offset_m: 3.04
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
