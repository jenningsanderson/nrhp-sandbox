---
nrhp_ref: '91001554'
nrhp_refs_all:
- '91001554'
name: Selling Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 610 SW. Alder St.
gers_id: f839a631-eef2-4454-bdae-fc5ecfeaaff7
status: finished
publishable: true
held_reason: null
lon: -122.67868985
lat: 45.51959433333334
eave_height_m: 45.0
total_height_m: 45.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001554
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
source_script: pipeline/manual/91001554.py
model_file: models/oregon/multnomah/models-by-gers/f839a631-eef2-4454-bdae-fc5ecfeaaff7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67868985
  lat: 45.51959433333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000066248cb072ab5ec049731a587dc24640c26790276eab5ec02c1e28017bc24640b17b3c3e6bab5ec04497811486c246403e6c335f6fab5ec02b07c43588c24640563838c76fab5ec061ec736b88c2464066248cb072ab5ec049731a587dc24640
  bbox:
  - -122.6788751
  - 45.5193788
  - -122.6784206
  - 45.5197882
  index_anchor_offset_m: 3.48
---

# 91001554 — Selling Building

610 SW. Alder St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f839a631-eef2-4454-bdae-fc5ecfeaaff7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001554.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- L
- i
- g
- h
- t
-  
- c
- o
- u
- r
- t
-  
- w
- e
- s
- t
-  
- n
- o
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
- ;
-  
- s
- t
- o
- r
- e
- f
- r
- o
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

**Selling Building (91001554) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `f839a631-eef2-4454-bdae-fc5ecfeaaff7`
- Script: `pipeline/manual/91001554.py`
- Packet: `models/oregon/by-gers/f839a631-eef2-4454-bdae-fc5ecfeaaff7/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001554.pdf cache conflation/oregon/cache/91001554-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001554.pdf cache conflation/oregon/cache/91001554-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/91001554 

### Evidence read/viewed
Sec7+photos: 12-story Doyle building, cream terra-cotta lower 3 floors, buff Normandy brick shaft, wide equally-spaced windows, Florentine paired round-headed windows within larger arches at top 2 stories, terra-cotta modillion cornice.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Light court west not in footprint; storefront simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: roof/parapet fan was open at the top; ear-clipped flat roof and strengthened terra-cotta modillion cornice band.
- Iteration: fix applied in `pipeline/manual/91001554.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
