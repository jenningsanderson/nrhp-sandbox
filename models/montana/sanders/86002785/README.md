---
nrhp_ref: '86002785'
nrhp_refs_all:
- '86002785'
name: Northern Pacific Warehouse
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: Bounded by Preston Ave. and Main St. along Burlington Northern Right-of-Way
gers_id: c1d88a58-9747-4378-89dc-74951c6a77f9
status: finished
publishable: true
held_reason: null
lon: -115.34360591899997
lat: 47.59493633400007
eave_height_m: 3.9
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002785.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002785.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002785
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: ML footprint jagged/offset (161m2) but size/orientation plausible; walls follow
    polygon
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002785.py
model_file: models/montana/sanders/models-by-gers/c1d88a58-9747-4378-89dc-74951c6a77f9.gltf
index: models/montana/sanders/index.yaml
---

# 86002785 — Northern Pacific Warehouse

Bounded by Preston Ave. and Main St. along Burlington Northern Right-of-Way, Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `c1d88a58-9747-4378-89dc-74951c6a77f9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002785.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

ML footprint jagged/offset (161m2) but size/orientation plausible; walls follow polygon

## Gaps

- Chevron door pattern simplified to paneled doors; palette from B&W (dark weathered plank, light metal roof)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002785 Northern Pacific Warehouse — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially (2s pauses) into `conflation/batch2/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86002785.py`, footprint-rooted via `_batch2_builder.py`. No generic generator, no photo textures. Palette inferred from B&W photos + text materials (labeled in metadata).

View compared: west gable chevron doors + south dock vs photo looking east.

### Iteration 1 -> 2
Render1 builder gable fan twisted; replaced with planar gable prism along NE long axis, dock/doors retained.
Renders: render1, render2 (painter-sort artifacts on some roof/opening planes are render-only; glTF is double-sided).

### Evidence
- Text: rectangular plank-sided warehouse, metal gable roof, west chevron double doors+loft 2/2 window, east loft window, blank north, south doors to wooden loading dock
- Photo looking east: steep metal gable, dark plank walls, chevron doors under loft window

### Remaining gaps / flags
- Chevron door pattern simplified to paneled doors; palette from B&W (dark weathered plank, light metal roof)
- Footprint: ML footprint jagged/offset (161m2) but size/orientation plausible; walls follow polygon

### Independent review (render3, 2026-12-27) — publishable
Reviewer did not sculpt. Re-read cached nomination text, viewed nomination photos vs render2, fixed largest discrepancies, reran script arg 3 and viewed render3 (render3). Roof prism yaw 58deg was misaligned to the SW-NE footprint axis (~46deg) and overhung the walls; realigned and resized. Camera to SW so west gable chevron doors + south dock face viewer (was north blank side); chevron V battens and dock posts added. ML footprint jagged but size/orientation plausible; publishable.
