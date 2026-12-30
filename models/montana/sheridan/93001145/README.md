---
nrhp_ref: '93001145'
nrhp_refs_all:
- '93001145'
name: Rocky Valley Lutheran Church
state: montana
county: Sheridan
county_slug: sheridan
city: Dooley
address: Jct. of Ueland St. and unnamed Co. Rd.
gers_id: 7cac015b-0bba-433f-9015-497d60c61476
status: finished
publishable: true
held_reason: null
lon: -104.38865660000002
lat: 48.8816604
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001145
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'Footprint 14.7x9.5m vs text 40x28ft (12.2x8.5m): ML polygon likely includes tower
    projection; followed as-is, tower placed at west edge.'
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001145.py
model_file: models/montana/sheridan/models-by-gers/7cac015b-0bba-433f-9015-497d60c61476.gltf
index: models/montana/sheridan/index.yaml
anchor:
  lon: -104.38865660000002
  lat: 48.8816604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000b16f2711e1185ac0d2a6ea1ed9704840655419c6dd185ac0d2a6ea1ed9704840655419c6dd185ac0d13e56f0db704840b16f2711e1185ac0d13e56f0db704840b16f2711e1185ac0d2a6ea1ed9704840
  bbox:
  - -104.388737
  - 48.881626
  - -104.388536
  - 48.881712
  index_anchor_offset_m: 13.04
---

# 93001145 — Rocky Valley Lutheran Church

Jct. of Ueland St. and unnamed Co. Rd., Dooley, Sheridan County, Montana.

Status **finished**. GERS `7cac015b-0bba-433f-9015-497d60c61476`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001145.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 14.7x9.5m vs text 40x28ft (12.2x8.5m): ML polygon likely includes tower projection; followed as-is, tower placed at west edge.

## Gaps

- No Overture height; heights by photo proportion
- Round tower window squared at this polygon count
- East exterior chimney 'now gone' per text - omitted, scar strip not modelled
- Weathered unpainted colour from text; photos B&W

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001145 Rocky Valley Lutheran Church, Dooley — manual review**

Photo viewpoint compared: Photo1 SW / photo3 south / photo front west. Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/93001145-Text.pdf, 93001145-Photos.pdf).

Iterations: Render1: gable infill covered south wall. Render2: custom end-gable roof, tower/spire at west. Render3: spire base narrowed to tower.

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: No Overture height; footprint larger than 28x40ft text; round window squared; east chimney gone per text, omitted.

### Independent review (render3) — FIXED, pass with gaps
Re-read Section 7 (28x40ft, faces west, 4 Gothic windows N+S, round window, 3 lantern openings), viewed 5 photos vs render2. Largest: tower wholly outside footprint, spire too fat/short, side lancets short/bowtie. Fixed: tower pulled onto footprint (projects ~1m west of gable), spire narrowed/heightened, lancets lengthened; openings quad fix. Render3 viewed: tower/spire, 4 south lancets, round window, door+transom match photo1/3. Remaining: footprint 14.7x9.5m larger than text dims, round window squared, east chimney gone per text (omitted), weathered colour inferred.
