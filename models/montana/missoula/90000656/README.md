---
nrhp_ref: '90000656'
nrhp_refs_all:
- '90000656'
name: Lucy Building
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 330 N. Higgins Ave.
gers_id: 90b88dba-335d-4ffd-9f0a-5f57b906081d
status: finished
publishable: true
held_reason: null
lon: -113.993174
lat: 46.87279886
eave_height_m: 9.27
total_height_m: 9.27
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000656
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000656.py
model_file: models/montana/missoula/models-by-gers/90b88dba-335d-4ffd-9f0a-5f57b906081d.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.993174
  lat: 46.87279886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000001aa8e738927f5cc02392d739bc6f4740ae19cf56947f5cc00807d6ccb56f4740761c9a0d8d7f5cc0ab3e575bb16f4740a7052ffa8a7f5cc01fcda2c1b76f47401aa8e738927f5cc02392d739bc6f4740
  bbox:
  - -113.9934289
  - 46.8726
  - -113.9928575
  - 46.8729317
  index_anchor_offset_m: 4.38
---

# 90000656 — Lucy Building

330 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `90b88dba-335d-4ffd-9f0a-5f57b906081d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000656.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story, early twentieth century commercial building with a flat roof, a projecting welded metal cornice
- stretcher bond high-fire brick walls with stretcher bond raised brick belt courses, quoined corners, wood frame windows, and a concrete foundation
- The cornice has molded fascia and modillions and dentils
- The stretcher bond belt coarses run above and below the upstairs windows. Belt courses display some polychroming
- The sides of the upstairs windows display alternating polychrome courses at the window edge
- The side windows are wood frame, double-hung, one-over-one units

## Gaps

- Polychroming represented by trim sill courses/quoins/inset panel, not per-brick colour
- Awning lettering/signage not modeled; curved canopy profile approximated in three segments
- Upper bay counts 12 north / 8 west / 12 south counted from Photos pp.1,3 and footprint bay spacing
- South ground-floor service openings inferred sparse from Photo p.3

## Judge / review summary

_No judge/review summary recorded in index.yaml._
