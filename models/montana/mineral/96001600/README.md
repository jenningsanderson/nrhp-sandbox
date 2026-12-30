---
nrhp_ref: '96001600'
nrhp_refs_all:
- '96001600'
name: Bestwick's Market
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: Railroad St., E of jct. with I-90
gers_id: 840fedb8-684a-4b15-bf1b-0986a3533ff1
status: finished
publishable: true
held_reason: null
lon: -114.47793988000001
lat: 47.0036144
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001600
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'True'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001600.py
model_file: models/montana/mineral/models-by-gers/840fedb8-684a-4b15-bf1b-0986a3533ff1.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.47793988000001
  lat: 47.0036144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000002aa50cc1969e5cc06f1926097880474083a5ba80979e5cc09b1a0d8574804740d1008349969e5cc02418bd0974804740aea06989959e5cc0f816d68d778047402aa50cc1969e5cc06f19260978804740
  bbox:
  - -114.477997
  - 47.0035412
  - -114.477877
  - 47.0036632
  index_anchor_offset_m: 18.35
---

# 96001600 — Bestwick's Market

Railroad St., E of jct. with I-90, Alberton, Mineral County, Montana.

Status **finished**. GERS `840fedb8-684a-4b15-bf1b-0986a3533ff1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001600.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- Overture footprint covers only original 2-story western block; lower eastern false-front additions (photos) absent from polygon, not modeled
- shutters/signage not modeled
- awning is non-historic per nomination, modeled as seen in photos

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001600 manual model review**

Photo pp.1,3 vs render: white 2-story false front, 2 upper windows, storefront+awning, gable behind parapet, 2 chimneys all present. Iter1 az35 hid front; iter2-3 az100 photo viewpoint. GAP: footprint is only original western block; lower eastern additions in photo absent from polygon (footprintMismatch).

Iterations: 3 (render1 -> render2, viewed vs nomination photos each time). Note: bowtie/hourglass window artifacts in PNG renders are the shared renderer's painter depth-sort on large wall triangles; glTF opening geometry is planar quads offset from wall.

### Independent review (2026-12-24, not sculptor) — verdict: FIXED

Read nomination text cache (`conflation/batch2/cache/96001600-Text.pdf`), viewed nomination photos via pdftoppm, viewed render2, script and metadata; compared footprint/roof/stories/bays/features/material; fixed largest discrepancies in `pipeline/manual/96001600.py`, reran, viewed render3 (render3), iterated once more where render3 showed a defect.

Footprint: Honest/incomplete, not wrong building: 5.9x12.4m polygon is original 2-story western block only; lower eastern false-front additions in photos absent, so model is partial building.

Fixes: ridge lowered 7.9->7.15m below raised false-front cornice (gable triangle poked through parapet in render2); lighter clapboard/metal roof; brick chimneys colored (were wall-cream).

Remaining: eastern additions unmodeled (no polygon); shutters/signage unmodeled.

Metadata: `independentReview` in models/montana/by-gers/840fedb8-684a-4b15-bf1b-0986a3533ff1/metadata.json (held=false); model 24028 bytes, 124 triangles. Bowtie/painter artifacts in PNG are renderer depth-sort, not glTF geometry.
