---
nrhp_ref: '97001453'
nrhp_refs_all:
- '97001453'
name: Methodist Episcopal Church South
state: montana
county: Ravalli
county_slug: ravalli
city: Corvallis
address: Jct. of First St. and Eastside Hwy.
gers_id: 35500a27-9ca1-486b-af12-dfa9eb9d7b2c
status: finished
publishable: true
held_reason: null
lon: -114.114526
lat: 46.31598971428571
eave_height_m: 4.3
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001453
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 14.5x11.8m L-shape consistent with T-plan+hall+tower envelope
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to
    conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script
    pipeline/manual/97001453.py rooted in Overture footprint/GERS, no generic generator, no photo textures.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97001453.py
model_file: models/montana/ravalli/models-by-gers/35500a27-9ca1-486b-af12-dfa9eb9d7b2c.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.114526
  lat: 46.31598971428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000005eb9de3653875cc0bf9a0304732847406a334e4354875cc0bf9a0304732847406a334e4354875cc0664f029b73284740e02f664b56875cc0664f029b73284740e02f664b56875cc0508f6d19702847405eb9de3653875cc0508f6d19702847405eb9de3653875cc0bf9a030473284740
  bbox:
  - -114.114642
  - 46.315921
  - -114.114454
  - 46.316028
  index_anchor_offset_m: 17.51
---

# 97001453 — Methodist Episcopal Church South

Jct. of First St. and Eastside Hwy., Corvallis, Ravalli County, Montana.

Status **finished**. GERS `35500a27-9ca1-486b-af12-dfa9eb9d7b2c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97001453.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 14.5x11.8m L-shape consistent with T-plan+hall+tower envelope

## Gaps

- Broach prism simplified
- Cut-shingle gable texture not modeled
- Hall/nave roof junction approximate within L footprint

## Judge / review summary

Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/97001453.py rooted in Overture footprint/GERS, no generic generator, no photo textures. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97001453 manual model review**

Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/97001453.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

White Gothic church, transept triplet, SE tower octagonal spire, west hall. Render1 spire cone from ground + tower/triplet protruding; fixed manual spire, pulled tower/triplet to walls render2.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): publishable. Transept shrunk to footprint south wall so triplet sits on gable face (was hidden inside prism), south singles replacing 5-panel row overlapping triplet, tower narrowed, spire slimmed/tallened (r1.28, apex 14.3) + finial, belfry openings reduced. Remaining: broach/cut-shingle simplification, hall junction approximate. Iterations: 3.
