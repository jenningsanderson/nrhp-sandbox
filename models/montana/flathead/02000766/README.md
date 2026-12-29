---
nrhp_ref: '02000766'
nrhp_refs_all:
- '02000766'
name: Great Northern Railway Passenger and Freight Depot and Division Office
state: montana
county: Flathead
county_slug: flathead
city: Whitefish
address: 500 Depot St.
gers_id: 59ffd6c3-1c7c-4d0b-8ab1-7ff2e89e60ed
status: finished
publishable: true
held_reason: null
lon: -114.3356323
lat: 48.4135888
eave_height_m: 6.5
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000766.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000766.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000766
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: Overture polygon 54.2x18.5m includes plank platform and non-contributing
    baggage building at SW; depot itself 45.7x11.0m (36x150ft NRHP) centred in polygon with platform slabs.
    Baggage building deliberately not modelled.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000766.py
model_file: models/montana/flathead/models-by-gers/59ffd6c3-1c7c-4d0b-8ab1-7ff2e89e60ed.gltf
index: models/montana/flathead/index.yaml
---

# 02000766 — Great Northern Railway Passenger and Freight Depot and Division Office

500 Depot St., Whitefish, Flathead County, Montana.

Status **finished**. GERS `59ffd6c3-1c7c-4d0b-8ab1-7ff2e89e60ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000766.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, frame Tudor Revival-style building completed in 1928
- measures 36 feet by 150 feet
- clipped gable roof has wide, slightly flared eaves and is covered with green composition shingles
- cladding above the second-story windows is stucco with decorative half timbers, and there is a band containing quatrefoil designs above the windows
- north (front) elevation of the depot faces the railroad tracks
- two large clipped-gable wall dormers, a central steep-gabled wall dormer, and two small shed-roofed dormers

## Footprint mismatch

Moderate: Overture polygon 54.2x18.5m includes plank platform and non-contributing baggage building at SW; depot itself 45.7x11.0m (36x150ft NRHP) centred in polygon with platform slabs. Baggage building deliberately not modelled.

## Gaps

- Heights estimated from stories/photos (eave 6.7m ridge 10.8m); manifest area-default total 9.7m superseded
- Bay spacing/window counts on long facades regularised from text
- WHITEFISH west lettering modelled as blank band (no lettering)
- Fire escapes simplified to south exterior stair; snow stabilizers omitted
- Baggage building (non-contributing c.1997), gardens, parking, engine not modelled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
