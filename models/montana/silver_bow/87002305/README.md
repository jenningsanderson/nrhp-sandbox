---
nrhp_ref: '87002305'
nrhp_refs_all:
- '87002305'
name: Longfellow Grade School
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 1629 Roosevelt Ave.
gers_id: b0e84954-75e0-47fd-853e-aec49ac90623
status: finished
publishable: true
held_reason: null
lon: -112.5157878
lat: 45.979574
eave_height_m: 5.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002305
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture footprint is a 7.8x6.6m rectangle (provisional, low confidence)
    — far too small for the school. Sculpted evidence form ~52m wide x ~30m deep U-plan centered on footprint
    centroid, north facade to Roosevelt Ave; do not use polygon as building extent.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002305.py
model_file: models/montana/silver_bow/models-by-gers/b0e84954-75e0-47fd-853e-aec49ac90623.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.5157878
  lat: 45.979574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a680b4ff01215cc0fe65f7e461fd4640a680b4ff01215cc0d36a48dc63fd4640282b86ab03215cc0d36a48dc63fd4640282b86ab03215cc0fe65f7e461fd4640a680b4ff01215cc0fe65f7e461fd4640
  bbox:
  - -112.515849
  - 45.97955
  - -112.515747
  - 45.97961
  index_anchor_offset_m: 1.03
---

# 87002305 — Longfellow Grade School

1629 Roosevelt Ave., Butte, Silver Bow County, Montana.

Status **finished**. GERS `b0e84954-75e0-47fd-853e-aec49ac90623`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002305.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story U-shaped Collegiate Gothic style structure with a flat roof
- polychromated brick veneer with sandstone and white terra cotta trim
- north facade has the main entrance with a recessed entry flanked by towers with mock-crenelated towers
- Tudor arch with carved sandstone detailing
- four sandstone quatrefoils topped with a crenellation
- bays closest to the entry are two sets of three 6/6 double-hung windows

## Footprint mismatch

MAJOR: Overture footprint is a 7.8x6.6m rectangle (provisional, low confidence) — far too small for the school. Sculpted evidence form ~52m wide x ~30m deep U-plan centered on footprint centroid, north facade to Roosevelt Ave; do not use polygon as building extent.

## Gaps

- Evidence scale ~52x30m estimated from photo bay proportions + 40x60ft gym; no dimensioned plan in nomination
- Addition extents/heights simplified from Photos pp.5,7,13
- Name panel blank, no lettering; quatrefoils as discs
- Polychrome brick shown as single brick material with terra-cotta trim

## Judge / review summary

_No judge/review summary recorded in index.yaml._
