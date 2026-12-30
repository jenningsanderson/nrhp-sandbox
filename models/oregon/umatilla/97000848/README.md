---
nrhp_ref: '97000848'
nrhp_refs_all:
- '97000848'
name: Umatilla County Library
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 214 N. Main St.
gers_id: cba8aed0-6178-4f82-bf73-a389b8c213fb
status: finished
publishable: true
held_reason: null
lon: -118.7885867764706
lat: 45.67453699411765
eave_height_m: 6.35
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000848
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable** (held preserved: false). independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000848.py
model_file: models/oregon/umatilla/models-by-gers/cba8aed0-6178-4f82-bf73-a389b8c213fb.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.7885867764706
  lat: 45.67453699411765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000955a39c574b25dc07445292158d6464035c52d3075b25dc03d128a085ad646405cfee8407bb25dc0736d03d259d64640a3db5c467bb25dc00d8eed105ad64640ea2bfea57bb25dc09c76e73f5ad64640c01ce2c47cb25dc06db0cb4b59d646406114a9d57cb25dc026d6f37f58d64640bb20c77b7ab25dc00bcff00b54d64640bb20c77b7ab25dc070ae06cd53d64640f8f9940879b25dc0edcfea8953d64640b01c210379b25dc04c3448c153d64640b8e864a975b25dc0e0d3410356d64640ffc5d8ae75b25dc09236fa3d56d64640121d5d0075b25dc045c7c49c56d64640bef0efd874b25dc0e548c21957d646401ef928c874b25dc0f70fd88b57d64640955a39c574b25dc07445292158d64640
  bbox:
  - -118.7888693
  - 45.6744244
  - -118.7883771
  - 45.6746292
  index_anchor_offset_m: 1.7
---

# 97000848 — Umatilla County Library

214 N. Main St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `cba8aed0-6178-4f82-bf73-a389b8c213fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000848.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Roof over solid V/stack footprint simplified hip-gable; painter-sort shows far-wing windows over roof
- Heights estimated; Overture 3.11 rejected; apsidal porch simplified

## Judge / review summary

Review verdicts: Verdict: **publishable** (held preserved: false). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000848 Umatilla County Library, Pendleton — REVIEW**

Status: **publishable**

Evidence: Substitute (no cache nomination; NOT nomination-photo-reviewed): Oregon Encyclopedia + Heritage record read (V-plan wings, Ionic pedimented portico, five arches/wing, clay tile), photo viewed (yellow stucco, tan basement, green tile roof, red-trim arches, white portico).

Iteration (render1 -> render2, vs substitute photo): Render1 viewed NE rear, roof dominant; changed to west portico viewpoint, lowered ridge, thickened columns. Render2 portico+wings read vs photo; painter-sort shows far-wing windows over roof.

Gaps/held: Overture height 3.11 contradicted, heights estimated; roof over solid V/stack footprint simplified; portico projects west per photo. No cached nomination Text/Photos in conflation/oregon/cache for this ref and NPS not fetched per instruction; substitute sources labelled in metadata materials. 

Script: `pipeline/manual/97000848.py` · Renders: render1, render2

### Independent review (iteration 3)

Verdict: **publishable** (held preserved: false).

Evidence: Nomination Text read (V-plan, 109x64x82ft, portico ~24ft, low greenish clay-tile gable, five fanlight windows SW+SE, apsidal/reading porch east, three chimneys, full basement SE) + Photos viewed (corner portico+wings, river elevation). Sculptor had missed cache.

Fixes vs render2: Portico narrowed 12.6->7.6m (~24ft per nomination) with central arch head/keystone + paired pilasters; roof ridge lowered 8.35->7.55 low-pitched; wing windows taller/wider five-per-wing; added three chimneys (footprint-rooted after render check).

Render3 viewed and checked; remaining gaps: Roof over solid V/stack footprint simplified hip-gable; painter-sort shows far-wing windows over roof; Heights estimated; Overture 3.11 rejected; apsidal porch simplified.

Renders: render1, render2, render3
