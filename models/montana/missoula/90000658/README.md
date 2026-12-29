---
nrhp_ref: '90000658'
nrhp_refs_all:
- '90000658'
name: Zip Auto
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 251 W. Main St.
gers_id: 877d2b5b-07b8-4c02-aa34-40942c532c8e
status: finished
publishable: true
held_reason: null
lon: -113.9978217
lat: 46.8718357
eave_height_m: 9.0
total_height_m: 6.38
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000658.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000658.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000658
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Polygon NE edge has a bulge/notch (two vertices) that bends the Main St facade;
    photo facade is straight, so NE edge straightened to the pts[4]-pts[1] plane (bulge ~2 m discarded).
    SE ell strip in polygon is only ~3.4 m wide, constraining ell garage door to 2.6 m. Rest of polygon
    used as-is.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000658.py
model_file: models/montana/missoula/models-by-gers/877d2b5b-07b8-4c02-aa34-40942c532c8e.gltf
index: models/montana/missoula/index.yaml
---

# 90000658 — Zip Auto

251 W. Main St., Missoula, Missoula County, Montana.

Status **finished**. GERS `877d2b5b-07b8-4c02-aa34-40942c532c8e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000658.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story poured concrete, L-shaped, Art Moderne style automobile repair shop with a flat roof
- four Main Street-side bays, large, multipane garage doors and windows, decorative, inset stripping
- fronts on both streets as it sports two primary facades
- slightly projecting sheet-metal-covered concrete cornice
- eastern-most bay about one and one-half feet taller
- inset chevron ornamentation

## Footprint mismatch

Polygon NE edge has a bulge/notch (two vertices) that bends the Main St facade; photo facade is straight, so NE edge straightened to the pts[4]-pts[1] plane (bulge ~2 m discarded). SE ell strip in polygon is only ~3.4 m wide, constraining ell garage door to 2.6 m. Rest of polygon used as-is.

## Gaps

- Sign lettering omitted by rule: blank sign fields/bands + chevron geometry only
- Manifest 9.0 m class-default height rejected; parapet 5.2/ZIP 5.65/pylon 6.38 m by photo proportion + text 1.5 ft step
- West polygon jogs kept as-is; interior pits/wall not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
