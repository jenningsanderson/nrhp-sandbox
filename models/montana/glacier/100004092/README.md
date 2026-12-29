---
nrhp_ref: '100004092'
nrhp_refs_all:
- '100004092'
name: Glacier Park Women's Club
state: montana
county: Glacier
county_slug: glacier
city: East Glacier Park
address: SE Corner of US Highway 2 and Glacier Ave.
gers_id: b16b2007-dfed-4d4e-ab55-78a826ac5690
status: finished
publishable: true
held_reason: null
lon: -113.2178773
lat: 48.442762
eave_height_m: 3.52
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004092
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'ML footprint 21.3x11.8m vs nomination 32x80ft (9.8x24.4m): ML polygon is shorter
    and wider (porch/eaves merged). Model is 20.8m long x 9.8m wide rooted inside ML footprint; length
    shortfall vs text flagged.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004092.py
model_file: models/montana/glacier/models-by-gers/b16b2007-dfed-4d4e-ab55-78a826ac5690.gltf
index: models/montana/glacier/index.yaml
---

# 100004092 — Glacier Park Women's Club

SE Corner of US Highway 2 and Glacier Ave., East Glacier Park, Glacier County, Montana.

Status **finished**. GERS `b16b2007-dfed-4d4e-ab55-78a826ac5690`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004092.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular 32' x 80' one-story, front-gable, log building
- features saddle notching and hipped open porch across its entry façade
- full-width hipped-roof open porch supported by four evenly-spaced peeled log posts
- Wood shingles fill the gable end
- south elevation features four evenly-spaced window openings
- easternmost opening features a ribbon of three original wood-frame, one-over-one, double-hung windows

## Footprint mismatch

ML footprint 21.3x11.8m vs nomination 32x80ft (9.8x24.4m): ML polygon is shorter and wider (porch/eaves merged). Model is 20.8m long x 9.8m wide rooted inside ML footprint; length shortfall vs text flagged.

## Gaps

- Photos PDF returns a 90px placeholder PNG, not a PDF; photos viewed embedded in Text PDF pp.30-36,41-47.
- Log courses suggested by clapboard texture + corner log-end blocks, not individual round logs.
- Heights: eave kept at Overture 3.52m (modeled 3.5), peak 6.4m by photo pitch vs Overture total 6.23m.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
