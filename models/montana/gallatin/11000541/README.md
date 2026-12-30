---
nrhp_ref: '11000541'
nrhp_refs_all:
- '11000541'
name: Lonesomehurst Cabin
state: montana
county: Gallatin
county_slug: gallatin
city: West Yellowstone
address: Lonesomehurst Residential Residence Blk. A., Lot 1.
gers_id: 53fc9d47-32c9-4b97-9a47-7e7f76239215
status: finished
publishable: true
held_reason: null
lon: -111.2358932
lat: 44.7412846
eave_height_m: 2.9
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000541
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/11000541.py
model_file: models/montana/gallatin/models-by-gers/53fc9d47-32c9-4b97-9a47-7e7f76239215.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.2358932
  lat: 44.7412846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000705f07ce19cf5bc028ba2efce05e4640a708707a17cf5bc028ba2efce05e4640a708707a17cf5bc0de718a8ee45e4640705f07ce19cf5bc0de718a8ee45e4640705f07ce19cf5bc028ba2efce05e4640
  bbox:
  - -111.23595
  - 44.741241
  - -111.235808
  - 44.74135
  index_anchor_offset_m: 13.42
---

# 11000541 — Lonesomehurst Cabin

Lonesomehurst Residential Residence Blk. A., Lot 1., West Yellowstone, Gallatin County, Montana.

Status **finished**. GERS `53fc9d47-32c9-4b97-9a47-7e7f76239215`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000541.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000541 Lonesomehurst Cabin — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/11000541.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: Steep gable + screened east porch vs Text-PDF photos.

### Iteration 1 -> 2
Render1 porch glass too blue/prominent; darkened glass, raised siding railing, added screen mullions/posts, re-aimed az65 to east porch. West shed wing, gable windows, stovepipes retained.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
Photos PDF not digitized (placeholder); photos from Text PDF cited. Outhouse/boathouse not modeled.

### Independent review 2026-12-24 — FIXED
Independent review read Text cache, viewed Text-PDF photos (Photos PDF placeholder confirmed) + render2. Fixed render3 (az35 east porch+south gable): planar steep gable, dark screen replacing blue glass band, solid SE 1973 addition (was screened), propped plywood porch shutters on poles, panel openings. Remaining: outhouse/boathouse not modeled, substitute photo source cited.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
