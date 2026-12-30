---
nrhp_ref: '96000121'
nrhp_refs_all:
- '96000121'
name: Stokes, Francis Marion, Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2253 NW. Pettygrove St.
gers_id: 1bfe216f-7067-4dff-88dd-adca2498dbaa
status: finished
publishable: true
held_reason: null
lon: -122.6978741
lat: 45.5328846
eave_height_m: 7.9
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000121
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
source_script: pipeline/manual/96000121.py
model_file: models/oregon/multnomah/models-by-gers/1bfe216f-7067-4dff-88dd-adca2498dbaa.gltf
index: models/oregon/multnomah/index.yaml
---

# 96000121 — Stokes, Francis Marion, Fourplex

2253 NW. Pettygrove St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1bfe216f-7067-4dff-88dd-adca2498dbaa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- C
- u
- r
- v
- e
- d
-  
- p
- o
- r
- c
- h
-  
- e
- n
- c
- l
- o
- s
- u
- r
- e
- s
- /
- b
- a
- l
- c
- o
- n
- e
- t
- s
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
- r
- e
- c
- t
- i
- l
- i
- n
- e
- a
- r
- ;
-  
- r
- e
- a
- r
-  
- g
- a
- r
- a
- g
- e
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
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Stokes, Francis Marion, Fourplex (96000121) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `1bfe216f-7067-4dff-88dd-adca2498dbaa`
- Script: `pipeline/manual/96000121.py`
- Packet: `models/oregon/by-gers/1bfe216f-7067-4dff-88dd-adca2498dbaa/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000121.pdf cache conflation/oregon/cache/96000121-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000121.pdf cache conflation/oregon/cache/96000121-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/96000121 

### Evidence read/viewed
Sec7+photos: 1926 2-story+basement buff stucco fourplex 40x48ft, Moorish entry arch porch, tile shed hoods, arched 2nd windows tile accents, twisted-column double lunette over entry, tripartite ground front windows, curved side porch enclosures + half-round balconets, flat parapet roof.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Curved porch enclosures/balconets approximated rectilinear; rear garage not in footprint.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: flat parapet roof was a fan covering the court side; ear-clipped footprint roof and parapet band (40x48ft, footprint close).
- Iteration: fix applied in `pipeline/manual/96000121.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
