---
nrhp_ref: '93001562'
nrhp_refs_all:
- '93001562'
name: Tudor Arms Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1811 NW. Couch St.
gers_id: da4cc174-5bbb-4874-bab6-3084b5435c5b
status: finished
publishable: true
held_reason: null
lon: -122.6894689
lat: 45.5237563
eave_height_m: 15.2
total_height_m: 16.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001562
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001562.py
model_file: models/oregon/multnomah/models-by-gers/da4cc174-5bbb-4874-bab6-3084b5435c5b.gltf
index: models/oregon/multnomah/index.yaml
---

# 93001562 — Tudor Arms Apartments

1811 NW. Couch St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `da4cc174-5bbb-4874-bab6-3084b5435c5b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001562.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- C
- o
- u
- r
- t
-  
- f
- o
- o
- t
- p
- r
- i
- n
- t
-  
- k
- e
- p
- t
- ;
-  
- b
- a
- l
- c
- o
- n
- i
- e
- s
- /
- f
- i
- r
- e
-  
- e
- s
- c
- a
- p
- e
- /
- a
- r
- c
- h
-  
- o
- r
- n
- a
- m
- e
- n
- t
-  
- s
- i
- m
- p
- l
- i
- f
- i
- e
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Tudor Arms Apartments (93001562) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `da4cc174-5bbb-4874-bab6-3084b5435c5b`
- Script: `pipeline/manual/93001562.py`
- Packet: `models/oregon/by-gers/da4cc174-5bbb-4874-bab6-3084b5435c5b/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001562.pdf cache conflation/oregon/cache/93001562-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001562.pdf cache conflation/oregon/cache/93001562-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/93001562 

### Evidence read/viewed
Sec7+photos: 5-story U-plan 10x54ft light court opening Couch St, rusticated concrete ground 10/1 sash, terra-cotta water table, 2nd white terra cotta with brick panels horizontal stripes, brick 3rd-5th terra-cotta lintels/sills/quoins offsets, paired balconies wings Couch + 18th wrought iron, 5th terra-cotta bands cornice brick parapet open balustrades half-round projections finials quoined corners, elaborate terra-cotta court archway pilasters/entablature.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Court footprint kept; balconies/fire escape/arch ornament simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: flat roof missing over U-plan (hollow court walls); ear-clipped footprint roof preserving 10x54ft light court, parapet band added.
- Iteration: fix applied in `pipeline/manual/93001562.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
