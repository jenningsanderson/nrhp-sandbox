---
nrhp_ref: '03000321'
nrhp_refs_all:
- '03000321'
name: Evaro School
state: montana
county: Missoula
county_slug: missoula
city: Evaro
address: 6688 Grooms Rd.
gers_id: 90c46912-4856-4e36-9361-5a9e99294fe5
status: finished
publishable: true
held_reason: null
lon: -114.09065529699996
lat: 47.033987644000035
eave_height_m: null
total_height_m: 3.1442253589630127
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000321
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Rotated hexagon footprint includes north additions; followed as-is, roof ridge along
    long axis.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/03000321.py
model_file: models/montana/missoula/models-by-gers/90c46912-4856-4e36-9361-5a9e99294fe5.gltf
index: models/montana/missoula/index.yaml
---

# 03000321 — Evaro School

6688 Grooms Rd., Evaro, Missoula County, Montana.

Status **finished**. GERS `90c46912-4856-4e36-9361-5a9e99294fe5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000321.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Rotated hexagon footprint includes north additions; followed as-is, roof ridge along long axis.

## Gaps

- Overture heightM 3.14 rejected as eave-only/too low; heights photo proportion
- Teacherage/shed additions merged in footprint polygon; shed roofs not separately massed
- Ribbon windows plain glass, 9/9 muntins not modelled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000321 Evaro School — manual review**

Photo viewpoint compared: South elevation photo1 / north / east / west. Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/03000321-Text.pdf, 03000321-Photos.pdf).

Iterations: Render1: builder infill covered ribbon windows, belfry floating, chimney oversized, door overlapped windows. Render2: custom side-gable roof, belfry at east ridge, smaller chimney, SE door box.

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: Overture height 3.14 rejected; additions merged in footprint, shed roofs not separately massed; muntins not modelled.

### Independent review (render3) — FIXED, pass with gaps
Re-read Section 7 (side-gable, 6 ribbon 9/9 windows south, enclosed entry east end, belfry east ridge, east pair + vent, north teacherage/shed additions), viewed south/north/east/west photos vs render2. Largest: entrance was a floating door slab overlapping ribbon, belfry cap oversized flat pyramid, chimney oversized, roof shallow. Fixed: entrance enclosure massed at SE corner east of ribbon, belfry slimmed/heightened, chimney slimmed, ridge 6.5m; openings quad fix (6 ribbon windows now render). Render3 viewed vs photo1. Remaining: additions merged in footprint, muntins not modelled, heightM 3.14 rejected.
