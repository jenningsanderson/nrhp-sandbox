---
nrhp_ref: '94001219'
nrhp_refs_all:
- '94001219'
name: Shipley, U. G., House and Garden
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 260 Washington St., S
gers_id: f15b96c0-2b91-41b3-9551-2f016e27815e
status: finished
publishable: true
held_reason: null
lon: -123.04692060909092
lat: 44.92405780000001
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001219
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
source_script: pipeline/manual/94001219.py
model_file: models/oregon/marion/models-by-gers/f15b96c0-2b91-41b3-9551-2f016e27815e.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04692060909092
  lat: 44.92405780000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000008f78680effc25ec071c56a9846764640b3db1d08ffc25ec081ae22484a764640ca422a7b01c35ec0512a86504a764640e7a0f07e01c35ec02fd0a40348764640d591239d01c35ec02fd0a40348764640ca703c9f01c35ec01d2334dd46764640dc7f098101c35ec088635ddc46764640703fe08101c35ec006291d514676464088c965ed00c35ec0dca96f4f46764640f4098fec00c35ec083024a9e467646408f78680effc25ec071c56a9846764640
  bbox:
  - -123.046974
  - 44.9240207
  - -123.0468159
  - 44.9241429
  index_anchor_offset_m: 5.95
---

# 94001219 — Shipley, U. G., House and Garden

260 Washington St., S, Salem, Marion County, Oregon.

Status **finished**. GERS `f15b96c0-2b91-41b3-9551-2f016e27815e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001219.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- M
- u
- l
- t
- i
- -
- g
- a
- b
- l
- e
-  
- r
- o
- o
- f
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
- w
- i
- t
- h
-  
- c
- r
- o
- s
- s
- -
- g
- a
- b
- l
- e
-  
- t
- i
- e
- r
-  
- o
- v
- e
- r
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
- g
- a
- b
- l
- e
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Shipley, U. G., House and Garden (94001219) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `f15b96c0-2b91-41b3-9551-2f016e27815e`
- Script: `pipeline/manual/94001219.py`
- Packet: `models/oregon/by-gers/f15b96c0-2b91-41b3-9551-2f016e27815e/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001219.pdf cache conflation/oregon/cache/94001219-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001219.pdf cache conflation/oregon/cache/94001219-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/94001219 

### Evidence read/viewed
Sec7+photos: English Arts&Crafts 2.5-story rectangular 35x38ft, stucco with wood-shingle upper, steep pitched multi-gabled wood-shingle roof, north small balcony + brick front porch, prominent east chimney, multi-paned windows, garage under home.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Multi-gable roof approximated with cross-gable tier over footprint gable.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: multi-gable roof lacked a front cross-gable over the north balcony/porch; added front dormer gable.
- Iteration: fix applied in `pipeline/manual/94001219.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
