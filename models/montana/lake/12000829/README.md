---
nrhp_ref: '12000829'
nrhp_refs_all:
- '12000829'
name: Dayton State Bank
state: montana
county: Lake
county_slug: lake
city: Dayton
address: 133 C St.
gers_id: 1a5f3b2a-071b-4bb9-b03b-d8869302b6f7
status: finished
publishable: true
held_reason: null
lon: -114.2753242
lat: 47.86401232
eave_height_m: 4.6
total_height_m: 5.78
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000829
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 9.5x9.4m square vs text 24x40ft rectangle; area exact, proportions off,
    composed on footprint
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to
    conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script
    pipeline/manual/12000829.py rooted in Overture footprint/GERS, no generic generator, no photo textures.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000829.py
model_file: models/montana/lake/models-by-gers/1a5f3b2a-071b-4bb9-b03b-d8869302b6f7.gltf
index: models/montana/lake/index.yaml
anchor:
  lon: -114.2753242
  lat: 47.86401232
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000966ab0ba9f915cc0bf7becd396ee47409dd497a59d915cc077b581e096ee474098cfa8af9d915cc052d32ea699ee4740c60556c49f915cc005dac29899ee4740966ab0ba9f915cc0bf7becd396ee4740
  bbox:
  - -114.2753764
  - 47.8639779
  - -114.275247
  - 47.864064
  index_anchor_offset_m: 19.37
---

# 12000829 — Dayton State Bank

133 C St., Dayton, Lake County, Montana.

Status **finished**. GERS `1a5f3b2a-071b-4bb9-b03b-d8869302b6f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000829.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 9.5x9.4m square vs text 24x40ft rectangle; area exact, proportions off, composed on footprint

## Gaps

- Lettering THE DAYTON STATE BANK not modeled
- Footprint square 9.5x9.4 vs text 7.3x12.2 (area matches 89m2); facade width/depth proportions distorted by ML footprint

## Judge / review summary

Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/12000829.py rooted in Overture footprint/GERS, no generic generator, no photo textures. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000829 manual model review**

Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/12000829.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

Egyptian Revival concrete bank, stepped entablature, paired square+round columns, storefront/transoms. Render1 round columns hidden; moved proud render2. Footprint square vs 24x40ft, area exact, labeled.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): publishable. Round columns moved proud, enlarged, light trim, tapered stacked shafts (prism shafts were painter-hidden stumps), taller entablature/stepped ends, lettering strip (no text), storefront mullions/wider door, side parapet band. Remaining: square footprint vs 24x40ft proportions, lettering not modeled. Iterations: 3.
