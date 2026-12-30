---
nrhp_ref: '02000104'
nrhp_refs_all:
- '02000104'
name: Finney House
state: montana
county: Madison
county_slug: madison
city: Nevada City
address: Jct. of Main and California Sts.
gers_id: b40f7f62-438e-48f5-8640-9b62a5719dbb
status: finished
publishable: true
held_reason: null
lon: -111.96901577999999
lat: 45.3077314
eave_height_m: 5.26
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000104
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000104.py
model_file: models/montana/madison/models-by-gers/b40f7f62-438e-48f5-8640-9b62a5719dbb.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -111.96901577999999
  lat: 45.3077314
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000068fdd24705fe5bc09e29745e63a74640fe4c182804fe5bc02d46b82462a7464028452bf702fe5bc05072874d64a7464093f5e51604fe5bc0c055438765a7464068fdd24705fe5bc09e29745e63a74640
  bbox:
  - -111.9690723
  - 45.3076826
  - -111.968931
  - 45.3077859
  index_anchor_offset_m: 1.16
---

# 02000104 — Finney House

Jct. of Main and California Sts., Nevada City, Madison County, Montana.

Status **finished**. GERS `b40f7f62-438e-48f5-8640-9b62a5719dbb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000104.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- composed of three masses: at front, a one and a half-story gableroofed log portion; at center, a one-story log cabin with a low-pitched roof; and at the rear, a stone root cellar
- measuring roughly 16'xl8', it was built of hewn logs with dovetail notching
- low-pitched board roof is supported by three log purlins
- log walls are chinked with mortar and rise about two feet above the first floor ceiling
- eaves of the gable are trimmed with simple decorative vergeboards
- simple shed porch with 4x4 posts and a rail of 1/4 x l l/2 square balusters spans the front of the house

## Gaps

- FOOTPRINT MISMATCH (major): Overture/Microsoft-ML polygon is a 6.78x9.24m rotated rectangle, too short for the three documented masses in line (~13.3m); front mass rooted on footprint SW end, center cabin and stone cellar built proud beyond the NE footprint edge. Do not treat ML polygon as full plan.
- Heights by text dimensions + photo proportion: front ridge 6.0m (manifest generic 6.68m and ML 5.26m both set aside), center ridge 3.65m, cellar ridge 3.0m.
- Front facade has no direct photo in pp.1-8 (porch/siding/door arrangement from Section 7 text); side window counts from pp.1,5 only.
- Log chinking, dovetail notching and vergeboards simplified (corner log-end stubs, clapboard texture); stone cellar uses roof material (single wall material in writer).
- Contributing outbuildings (summer kitchen, Cabin 1/2, sheds, privy, well) are separate resources and not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
