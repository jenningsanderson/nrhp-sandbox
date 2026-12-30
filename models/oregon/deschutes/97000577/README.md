---
nrhp_ref: '97000577'
nrhp_refs_all:
- '97000577'
name: Sather, Evan Andreas, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 7 NW. Tumalo Ave.
gers_id: a7fdfa8f-bded-4b84-9984-e97c11b9ce5f
status: finished
publishable: true
held_reason: null
lon: -121.3190376
lat: 44.056118
eave_height_m: 6.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000577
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
source_script: pipeline/manual/97000577.py
model_file: models/oregon/deschutes/models-by-gers/a7fdfa8f-bded-4b84-9984-e97c11b9ce5f.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.3190376
  lat: 44.056118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001cd0d2156c545ec00d7041b62c07464029cc7b9c69545ec0ddeba4be2c074640e20511a969545ec0573d601e32074640ec4b361e6c545ec087c1fc15320746401cd0d2156c545ec00d7041b62c074640
  bbox:
  - -121.319099
  - 44.056052
  - -121.318946
  - 44.056217
  index_anchor_offset_m: 2.18
---

# 97000577 — Sather, Evan Andreas, House

7 NW. Tumalo Ave., Bend, Deschutes County, Oregon.

Status **finished**. GERS `a7fdfa8f-bded-4b84-9984-e97c11b9ce5f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000577.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- F
- o
- o
- t
- p
- r
- i
- n
- t
-  
- r
- e
- c
- t
- a
- n
- g
- l
- e
-  
- i
- n
- c
- l
- u
- d
- e
- s
-  
- v
- e
- r
- a
- n
- d
- a
-  
- z
- o
- n
- e
- ;
-  
- p
- o
- r
- c
- h
-  
- w
- r
- a
- p
-  
- a
- p
- p
- r
- o
- x
- i
- m
- a
- t
- e
- d
-  
- o
- n
-  
- 3
-  
- s
- i
- d
- e
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Sather, Evan Andreas, House (97000577) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `a7fdfa8f-bded-4b84-9984-e97c11b9ce5f`
- Script: `pipeline/manual/97000577.py`
- Packet: `models/oregon/by-gers/a7fdfa8f-bded-4b84-9984-e97c11b9ce5f/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000577.pdf cache conflation/oregon/cache/97000577-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000577.pdf cache conflation/oregon/cache/97000577-Photos.pdf

### Evidence read/viewed
Sec7+photos: 2-story foursquare pyramidal hip roof, north pavilion wrapped 3 sides by shed veranda Tuscan colonnade with pedimented central gable, wide hip dormer, flared jettied string course, drop siding, wide 1/1 windows singly+paired, modillion eaves.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint rectangle includes veranda zone; porch wrap approximated on 3 sides.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: shed veranda wrapping 3 sides had no Tuscan colonnade in render2; added columns on front and both wrap sides.
- Iteration: fix applied in `pipeline/manual/97000577.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
