---
nrhp_ref: '91000801'
nrhp_refs_all:
- '91000801'
name: Smith, E. L., Building
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 213--215 Oak St.
gers_id: 2a4723e8-799d-4745-9761-05d2987df29c
status: finished
publishable: true
held_reason: null
lon: -121.51312511666667
lat: 45.70865584999999
eave_height_m: 9.8
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000801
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
source_script: pipeline/manual/91000801.py
model_file: models/oregon/hood_river/models-by-gers/2a4723e8-799d-4745-9761-05d2987df29c.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51312511666667
  lat: 45.70865584999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000639ef06dd5605ec0bd95dbacb0da4640cec7105bd5605ec07d87eccdb9da4640e5428aa6d8605ec02484a2d4b9da4640afa2f5a6d8605ec0d15735adb9da46403858eebbd8605ec0880c50bfb0da4640639ef06dd5605ec0bd95dbacb0da4640
  bbox:
  - -121.5132284
  - 45.7085167
  - -121.5130222
  - 45.7087961
  index_anchor_offset_m: 0.08
---

# 91000801 — Smith, E. L., Building

213--215 Oak St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `2a4723e8-799d-4745-9761-05d2987df29c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000801.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- o
- u
- t
- h
-  
- h
- i
- s
- t
- o
- r
- i
- c
-  
- a
- d
- d
- i
- t
- i
- o
- n
-  
- n
- o
- t
-  
- d
- i
- s
- t
- i
- n
- c
- t
-  
- i
- n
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
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Smith, E. L., Building (91000801) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `2a4723e8-799d-4745-9761-05d2987df29c`
- Script: `pipeline/manual/91000801.py`
- Packet: `models/oregon/by-gers/2a4723e8-799d-4745-9761-05d2987df29c/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000801.pdf cache conflation/oregon/cache/91000801-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000801.pdf cache conflation/oregon/cache/91000801-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/91000801 

### Evidence read/viewed
Sec7+photos: 2-story brick 50x100ft, brown brick with arched windows, decorative corbel courses, dramatic bracketed cornice, full-height corner pilasters, oriel windows west elevation, storefronts north, flat roof, 14ft to 2nd +16ft to roof deck.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
South historic addition not distinct in footprint.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: no flat roof geometry at all (hollow interior in render2); ear-clipped roof over the 50x100ft footprint and added bracketed cornice band.
- Iteration: fix applied in `pipeline/manual/91000801.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
