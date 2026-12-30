---
nrhp_ref: '90000628'
nrhp_refs_all:
- '90000628'
name: Oregon Short Line Passenger Depot
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: S. Montana St.
gers_id: f570699e-3634-44aa-9e79-0cce358bb1e1
status: finished
publishable: true
held_reason: null
lon: -112.63901234
lat: 45.21677848
eave_height_m: 5.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000628
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Central gable section projecting ~6ft SE/NW and two square SE bay windows protrude
    beyond the plain rotated-rectangle Overture polygon (42.7x13.0m), per text/photo; main block fits
    polygon.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000628.py
model_file: models/montana/beaverhead/models-by-gers/f570699e-3634-44aa-9e79-0cce358bb1e1.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.63901234
  lat: 45.21677848
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000000f5b1f7be2285cc03760a120c29b4640de718a8ee4285cc0245f09a4c49b46400b3d073bea285cc02f88484dbb9b4640e8274124e8285cc04289e0c9b89b46400f5b1f7be2285cc03760a120c29b4640
  bbox:
  - -112.6392963
  - 45.2165768
  - -112.6388233
  - 45.2169385
  index_anchor_offset_m: 4.37
---

# 90000628 — Oregon Short Line Passenger Depot

S. Montana St., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `f570699e-3634-44aa-9e79-0cce358bb1e1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000628.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story brick building with gently sloped hipped roof with widely overhanging eaves
- intersecting, gable-roofed section projects approximately 6' to both the east and west
- flared eaves of the gable-roofed portion are supported by decorative wooden brackets
- rectangular, green asbestos shingles
- gabled dormers... were removed during the 1970s
- corner quoining executed in cast concrete

## Footprint mismatch

Central gable section projecting ~6ft SE/NW and two square SE bay windows protrude beyond the plain rotated-rectangle Overture polygon (42.7x13.0m), per text/photo; main block fits polygon.

## Gaps

- Dormers removed 1970s deliberately not modeled (1989 condition)
- Exact bay-window u positions inferred from photos
- Sign plaque blank, no lettering
- Interior ticket/waiting rooms not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
