---
nrhp_ref: '80004592'
nrhp_refs_all:
- '80004592'
name: Gladstone Hotel
state: montana
county: McCone
county_slug: mccone
city: Circle
address: 101 Main St.
gers_id: 0b4a0523-d035-438d-94fb-a34514cd604f
status: finished
publishable: true
held_reason: null
lon: -105.58646076
lat: 47.417142840000004
eave_height_m: 7.25
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004592
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 29.4x11.1m rotated rectangle; width under text 15.2m, single polygon merges
    main+addition (no step); composed within envelope, address/road evidence supports match
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to
    conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script
    pipeline/manual/80004592.py rooted in Overture footprint/GERS, no generic generator, no photo textures.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80004592.py
model_file: models/montana/mccone/models-by-gers/0b4a0523-d035-438d-94fb-a34514cd604f.gltf
index: models/montana/mccone/index.yaml
anchor:
  lon: -105.58646076
  lat: 47.417142840000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000bac1ab4088655ac02a8afc9f68b54740c5a810348b655ac0fe2378e860b5474061bbc50d89655ac023a46e675fb5474056d4601a86655ac04e0af31e67b54740bac1ab4088655ac02a8afc9f68b54740
  bbox:
  - -105.5866213
  - 47.416974
  - -105.58631
  - 47.4172554
  index_anchor_offset_m: 37.7
---

# 80004592 — Gladstone Hotel

101 Main St., Circle, McCone County, Montana.

Status **finished**. GERS `0b4a0523-d035-438d-94fb-a34514cd604f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80004592.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 29.4x11.1m rotated rectangle; width under text 15.2m, single polygon merges main+addition (no step); composed within envelope, address/road evidence supports match

## Gaps

- Footprint width 11.1m vs text 50ft=15.2m; length 29.4m composed main 19.8m+addition 9.6m (text addition 65ft not reconciled)
- HOTEL sign/lettering not modeled
- South front altered panels simplified

## Judge / review summary

Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/80004592.py rooted in Overture footprint/GERS, no generic generator, no photo textures. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80004592 manual model review**

Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/80004592.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

2-story dark clapboard main + light block addition, parapet/cornice, awnings. Render1 window edges swapped (long/short); fixed counts W5/E6/S3 render2. Footprint 29.4x11.1 vs text 50ft width; composed main+addition, mismatch labeled.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): publishable. Light parapet/cornice bands (photo), sloped shed awnings replacing flat slabs, larger south/west display windows, smaller upper sash, light ground-floor band. Remaining: footprint width vs text, HOTEL sign not modeled, addition length unreconciled. Iterations: 3.
