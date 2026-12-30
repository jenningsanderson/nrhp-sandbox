---
nrhp_ref: '73001575'
nrhp_refs_all:
- '73001575'
name: Kam Wah Chung Company Building
state: oregon
county: Grant
county_slug: grant
city: John Day
address: Canton St., John Day City Park
gers_id: bf60c903-db79-4a04-a8a0-8b5a0a79e810
status: finished
publishable: true
held_reason: null
lon: -118.95687713333334
lat: 44.41869934444444
eave_height_m: 4.95
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001575
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/73001575.py
model_file: models/oregon/grant/models-by-gers/bf60c903-db79-4a04-a8a0-8b5a0a79e810.gltf
index: models/oregon/grant/index.yaml
anchor:
  lon: -118.95687713333334
  lat: 44.41869934444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e68af7883dbd5dc0bd416ac999354640daa8f34d3fbd5dc0b2231f0599354640f8db43673ebd5dc0de3eabcc9435464005be47a23cbd5dc0e95cf6909535464081c586133dbd5dc0be8f59ac97354640a5b50eb33cbd5dc065ba21d797354640cf62ced83cbd5dc0351ce093983546409330783d3dbd5dc08ef1176998354640e68af7883dbd5dc0bd416ac999354640
  bbox:
  - -118.9569888
  - 44.4186035
  - -118.9568258
  - 44.4187557
  index_anchor_offset_m: 4.76
---

# 73001575 — Kam Wah Chung Company Building

Canton St., John Day City Park, John Day, Grant County, Oregon.

Status **finished**. GERS `bf60c903-db79-4a04-a8a0-8b5a0a79e810`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001575.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Upper-story offset approximated; balcony/stair simplified
- Render1: wood upper storey overpowered stone base vs photo - upper volume shrunk, roof lowered

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73001575 Kam Wah Chung Company Building — REVIEW**

Status: **publishable**

Evidence: NHL text read (47x26.7ft, tuffa stone, pine upper smaller/offset, lean-tos, north wing), photos viewed (SE stair/balcony).

Iteration (render1 -> render2, vs photo): Render1 upper wood overpowered stone base; shrunk upper, lowered roof. Stair/balcony visible render2.

Gaps/held: Upper offset/balcony simplified.

Script: `pipeline/manual/73001575.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Signature east stair/balcony tiny/hidden in rear view; wood upper overpowered stone base.

Fix: Enlarged balcony platform/tall board rails/wider stair, shrunk upper story/roof, view changed AZ130->85 east front. Reran `python3 pipeline/manual/73001575.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **publishable**.
