---
nrhp_ref: '98000206'
nrhp_refs_all:
- '98000206'
name: Shinn, Horace J. and Ann S., Cottage
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 1308 Ash Ave.
gers_id: 3071015b-2e36-4da7-a180-ce5013f64b71
status: finished
publishable: true
held_reason: null
lon: -123.07064854638494
lat: 43.7987413689369
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000206
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint merged/oversize vs nomination cottage
  gaps_count: 1
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98000206.py
model_file: models/oregon/lane/models-by-gers/3071015b-2e36-4da7-a180-ce5013f64b71.gltf
index: models/oregon/lane/index.yaml
---

# 98000206 — Shinn, Horace J. and Ann S., Cottage

1308 Ash Ave., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `3071015b-2e36-4da7-a180-ce5013f64b71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000206.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint merged/oversize vs nomination cottage

## Gaps

- NW merged block not modelled; shared polygon split needed

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Shinn, Horace J. and Ann S., Cottage (98000206) — tranche 8 sculptor review**

- Status: **held** — HELD footprint 308m2 L-shape merged cottage+rear/garage volume oversize
- GERS: `3071015b-2e36-4da7-a180-ce5013f64b71`
- Script: `pipeline/manual/98000206.py`
- Packet: `models/oregon/by-gers/3071015b-2e36-4da7-a180-ce5013f64b71/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000206.pdf cache conflation/oregon/cache/98000206-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000206.pdf cache conflation/oregon/cache/98000206-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/98000206 

### Evidence read/viewed
Sec7+photos: Queen Anne 1.5-story hip-roof cottage, octagonal SE turret with conical bellcast tent roof+finial, cutaway wrap-around veranda S+E on Tuscan columns, cant bays east, steep south gable dormer, patterned-shingle frieze, rustic siding.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
HELD: L footprint 308m2/19.6x25m merges cottage with rear/north volume (new garage zone in text), oversize vs 1.5-story cottage; veranda cutaway approximated.
- Footprint mismatch: footprint merged/oversize vs nomination cottage
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: HELD confirmed (308m2 L footprint merges cottage+rear volume, oversize vs 1.5-storey cottage); turret conical cap strengthened for the held record only.
- Iteration: fix applied in `pipeline/manual/98000206.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **held** — HELD footprint 308m2 L-shape merged cottage+rear/garage volume oversize. Quality over count; no procedural generator used.
