---
nrhp_ref: '99000357'
nrhp_refs_all:
- '99000357'
name: Torgler, Frederick, Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 816-820 N. Russell St.
gers_id: 946294d6-57b1-4e61-ace6-76b75f8373e9
status: finished
publishable: true
held_reason: null
lon: -122.6750421625
lat: 45.540865175
eave_height_m: 8.7
total_height_m: 8.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000357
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
source_script: pipeline/manual/99000357.py
model_file: models/oregon/multnomah/models-by-gers/946294d6-57b1-4e61-ace6-76b75f8373e9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6750421625
  lat: 45.540865175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000cda9094735ab5ec0a23891aa37c54640167ce42032ab5ec025bb88a537c54640635e471c32ab5ec0bd81131b3dc54640e0d8b3e732ab5ec0e700c11c3dc54640697407b133ab5ec07cc0971d3dc5464027b0ef7934ab5ec0a53f451f3dc546401a8c6c4235ab5ec03aff1b203dc54640cda9094735ab5ec0a23891aa37c54640
  bbox:
  - -122.6751268
  - 45.5407607
  - -122.6749335
  - 45.5409279
  index_anchor_offset_m: 2.49
---

# 99000357 — Torgler, Frederick, Building

816-820 N. Russell St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `946294d6-57b1-4e61-ace6-76b75f8373e9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000357.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- o
-  
- n
- o
- m
- i
- n
- a
- t
- i
- o
- n
-  
- p
- h
- o
- t
- o
-  
- d
- e
- t
- a
- i
- l
-  
- b
- e
- y
- o
- n
- d
-  
- t
- e
- x
- t
-  
- i
- n
-  
- s
- h
- e
- e
- t
-  
- v
- i
- e
- w
- e
- d
- ;
-  
- c
- o
- r
- b
- e
- l
-  
- a
- r
- c
- h
- e
- s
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
-  
- b
- a
- n
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Torgler, Frederick, Building (99000357) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `946294d6-57b1-4e61-ace6-76b75f8373e9`
- Script: `pipeline/manual/99000357.py`
- Packet: `models/oregon/by-gers/946294d6-57b1-4e61-ace6-76b75f8373e9/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000357.pdf cache conflation/oregon/cache/99000357-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000357.pdf cache conflation/oregon/cache/99000357-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/99000357 

### Evidence read/viewed
Sec7: 1894 2-story brick two-part commercial block, north facade stairway entrance bay flanked by two primary storefront bays display windows bulkheads transoms recessed paired doors, symmetrically placed 2nd double-hung windows, east/south double-hung, horizontal banding between 2-story pilasters, flat roof round-arched corbelled brick cornice, drip/storefront cornices.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
No nomination photo detail beyond text in sheet viewed; corbel arches simplified band.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: flat roof was fan-open and upper windows rendered white; ear-clipped roof, corbelled cornice band, proud upper sash.
- Iteration: fix applied in `pipeline/manual/99000357.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
