---
nrhp_ref: '83002159'
nrhp_refs_all:
- '83002159'
name: Springfield General Hospital
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 846 F St.
gers_id: 40a0a9f3-ab2c-4759-8663-95666dd42445
status: finished
publishable: true
held_reason: null
lon: -123.01435402857143
lat: 44.051665771428574
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002159
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint oversize
  gaps_count: 1
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83002159.py
model_file: models/oregon/lane/models-by-gers/40a0a9f3-ab2c-4759-8663-95666dd42445.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.01435402857143
  lat: 44.051665771428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000070000002956b208eac05ec0d06adcf6980646406b0025f4e9c05ec0198ee733a0064640d50c045cebc05ec0ea094b3ca0064640ff8bb15debc05ec061ca1bbb9f064640c8a0c9b4ecc05ec031467fc39f06464028d714c8ecc05ec0dba2cc06990646402956b208eac05ec0d06adcf698064640
  bbox:
  - -123.014452
  - 44.0515431
  - -123.0142794
  - 44.051765
  index_anchor_offset_m: 1.84
---

# 83002159 — Springfield General Hospital

846 F St., Springfield, Lane County, Oregon.

Status **finished**. GERS `40a0a9f3-ab2c-4759-8663-95666dd42445`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002159.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint oversize

## Gaps

- Oversize/rear addition merged labelled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Springfield General Hospital (83002159) — tranche 8 sculptor review**

- Status: **held** — HELD footprint 318m2 vs 38x56ft nomination, merged/oversize
- GERS: `40a0a9f3-ab2c-4759-8663-95666dd42445`
- Script: `pipeline/manual/83002159.py`
- Packet: `models/oregon/by-gers/40a0a9f3-ab2c-4759-8663-95666dd42445/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002159.pdf cache conflation/oregon/cache/83002159-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002159.pdf cache conflation/oregon/cache/83002159-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/83002159 

### Evidence read/viewed
Sec7+photos: 2-story shiplap 38x56ft, gable ridge follows long axis, small cross-axial gables centred in side elevations, full-width two-story south veranda solid railings on posts, overhanging eaves exposed rafters + triangular gable brackets.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
HELD: footprint 318m2 13.8x24.5m vs nomination 38x56ft (~198m2); merged veranda/rear addition oversize.
- Footprint mismatch: footprint oversize
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: HELD confirmed (318m2 vs 38x56ft nomination, merged veranda/rear oversize); two-storey south veranda posts/rails added for the held record only.
- Iteration: fix applied in `pipeline/manual/83002159.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **held** — HELD footprint 318m2 vs 38x56ft nomination, merged/oversize. Quality over count; no procedural generator used.
