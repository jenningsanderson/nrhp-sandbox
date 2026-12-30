---
nrhp_ref: '77001111'
nrhp_refs_all:
- '77001111'
name: Sherlock Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 309 SW 3rd Ave.
gers_id: 79af348f-38ef-4c7c-97bb-2a175f277d98
status: finished
publishable: true
held_reason: null
lon: -122.67456505
lat: 45.52086143333333
eave_height_m: 26.5
total_height_m: 26.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001111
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
source_script: pipeline/manual/77001111.py
model_file: models/oregon/multnomah/models-by-gers/79af348f-38ef-4c7c-97bb-2a175f277d98.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67456505
  lat: 45.52086143333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000e90c8cbc2cab5ec04d56fb2aafc246409b3e96992dab5ec0b21b6ca0afc24640cab95ee42fab5ec0f814a529a7c24640509951e229ab5ec01d6dc1f7a3c24640ec7df49727ab5ec0d773886eacc24640e90c8cbc2cab5ec04d56fb2aafc24640
  bbox:
  - -122.6747981
  - 45.5206289
  - -122.6742916
  - 45.5209847
  index_anchor_offset_m: 6.24
---

# 77001111 — Sherlock Building

309 SW 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `79af348f-38ef-4c7c-97bb-2a175f277d98`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001111.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- c
- h
- a
- m
- f
- e
- r
- e
- d
-  
- p
- e
- n
- t
- a
- g
- o
- n
-  
- a
- c
- c
- e
- p
- t
- e
- d
- ;
-  
- s
- o
- u
- t
- h
- /
- w
- e
- s
- t
-  
- s
- o
- l
- i
- d
-  
- w
- a
- l
- l
- s
-  
- g
- i
- v
- e
- n
-  
- r
- h
- y
- t
- h
- m
-  
- (
- l
- i
- g
- h
- t
- -
- w
- e
- l
- l
-  
- o
- n
- l
- y
-  
- i
- n
-  
- t
- e
- x
- t
- )
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Sherlock Building (77001111) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `79af348f-38ef-4c7c-97bb-2a175f277d98`
- Script: `pipeline/manual/77001111.py`
- Packet: `models/oregon/by-gers/79af348f-38ef-4c7c-97bb-2a175f277d98/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001111.pdf cache conflation/oregon/cache/77001111-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001111.pdf cache conflation/oregon/cache/77001111-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/77001111 

### Evidence read/viewed
Sec7+photos: 6-story red brick, 100x100ft, brick piers with stone trim, round-arch bays with 3 windows/bay on typical floors, arched 5th, rectangular 6th between belt courses, storefronts flanking central east entry, stucco frieze+sheet-metal cornice at 2nd and bracketed crown cornice.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint chamfered pentagon accepted; south/west solid walls given rhythm (light-well only in text).
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: crown cornice/roof were weak and fan-open; added bracketed crown band and ear-clipped flat roof (6 floor rows verified in script: storefront+2nd+3 arched+6th).
- Iteration: fix applied in `pipeline/manual/77001111.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
