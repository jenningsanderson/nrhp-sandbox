---
nrhp_ref: '05001177'
nrhp_refs_all:
- '05001177'
name: Hepburn, John, Place
state: montana
county: Park
county_slug: park
city: Emigrant
address: 626 E. River Rd.
gers_id: 012d5230-449c-4a2f-bc68-035c49d10472
status: finished
publishable: true
held_reason: null
lon: -110.8320419
lat: 45.2943876
eave_height_m: 3.1
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001177
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 10.3x5.9m rotated rectangle plausible for residence within 5-building
    complex; other contributing buildings not in this polygon
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to
    conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script
    pipeline/manual/05001177.py rooted in Overture footprint/GERS, no generic generator, no photo textures.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05001177.py
model_file: models/montana/park/models-by-gers/012d5230-449c-4a2f-bc68-035c49d10472.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.8320419
  lat: 45.2943876
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000923b116940b55bc0adda3521ada5464009ba62eb3eb55bc035423f53afa54640eb8612d23fb55bc05227a089b0a546407308c14f41b55bc0cbbf9657aea54640923b116940b55bc0adda3521ada54640
  bbox:
  - -110.8321113
  - 45.294346
  - -110.8319653
  - 45.29445
  index_anchor_offset_m: 10.91
---

# 05001177 — Hepburn, John, Place

626 E. River Rd., Emigrant, Park County, Montana.

Status **finished**. GERS `012d5230-449c-4a2f-bc68-035c49d10472`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001177.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 10.3x5.9m rotated rectangle plausible for residence within 5-building complex; other contributing buildings not in this polygon

## Gaps

- Complex of 11 features; footprint assumed residence only, windmill/garages/sheds/trailer not modeled (separate footprints)
- T-plan compressed into rotated rectangle footprint; porch extends beyond footprint SE edge

## Judge / review summary

Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/05001177.py rooted in Overture footprint/GERS, no generic generator, no photo textures. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001177 manual model review**

Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/05001177.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

Half-log Rustic residence intersecting gables screened porch diamond windows. Render1 chimneys oversize/porch edge-on; reduced chimneys, porch azimuth render2. Footprint assumed residence in 11-feature complex; outbuildings/windmill not modeled, labeled.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): publishable. Porch screens now light screen material with dark muntins/rail (was solid dark glass band), porch-side door/windows removed from behind screens, rear windows 2 per text, chimneys/purlins reduced, gable ends wall-colored. Remaining: complex outbuildings/windmill not modeled, T-plan compressed, porch beyond footprint. Iterations: 3.
