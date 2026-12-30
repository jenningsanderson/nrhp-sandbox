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
  review: pipeline/manual-review/97001453-REVIEW.md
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
