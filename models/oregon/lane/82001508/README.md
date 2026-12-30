---
nrhp_ref: '82001508'
nrhp_refs_all:
- '82001508'
name: Eugene Hotel
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 222 E. Broadway
gers_id: 68339864-76b3-4fef-aa02-3a753d946ce9
status: finished
publishable: true
held_reason: null
lon: -123.08930671428571
lat: 44.04961071428571
eave_height_m: 21.5
total_height_m: 23.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001508
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint solid 48.4x47.5m rectangle does not cut north light court; U composed
    inside envelope, court left open in model
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82001508.py
model_file: models/oregon/lane/models-by-gers/68339864-76b3-4fef-aa02-3a753d946ce9.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08930671428571
  lat: 44.04961071428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002fb65a71bbc55ec00d18247d5a064640e2d3f775bbc55ec08395f9fd510646405885178eb1c55ec047d96cf651064640a5677a89b1c55ec0255af2785a06464046483888b1c55ec08192020b60064640d0961870bbc55ec06a50340f600646402fb65a71bbc55ec00d18247d5a064640
  bbox:
  - -123.0895667
  - 44.0493763
  - -123.0889607
  - 44.0498065
  index_anchor_offset_m: 12.01
---

# 82001508 — Eugene Hotel

222 E. Broadway, Eugene, Lane County, Oregon.

Status **finished**. GERS `68339864-76b3-4fef-aa02-3a753d946ce9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001508.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint solid 48.4x47.5m rectangle does not cut north light court; U composed inside envelope, court left open in model

## Gaps

- Overture height 9.5m contradicted by 7 stories in text/photos; modelled ~21.5m eave
- Balcony infill, sign, interior/1956 rear addition simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001508 Eugene Hotel — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/82001508-Text.pdf` / `82001508-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/82001508.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `68339864-76b3-4fef-aa02-3a753d946ce9`. No generic generator, no photo textures.

View compared: 1926 historic + entrance portico. Matched: U wings, recessed centre, portico, parapet gables, window grid.

### Iteration 1 -> 2
flat-roof fan read as pitched roof -> slab roofs; court/portico retained. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
solid footprint does not cut light court; Overture height contradicted by 7 stories. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/68339864-76b3-4fef-aa02-3a753d946ce9/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: brown clay-tile colour on flat roof slabs read as pitched roofs; semicircular parapet gables were horizontal cylinders (blobs); portico undersized vs 1926 photo. Fixed: pale flat-roof material, vertical semicircular parapet fans on north front, portico enlarged (9.2m, arch 4.4x5.1m, arcade raised). Render3 viewed vs 1926 photo. Remaining: solid footprint does not cut light court (U composed in envelope); Overture height contradicted by 7 stories; balcony infill/sign simplified.
Metadata iterations=3, renders render1-3.
