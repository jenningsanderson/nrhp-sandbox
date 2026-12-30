---
nrhp_ref: '84002980'
nrhp_refs_all:
- '84002980'
name: Smith, N. P., Pioneer Hardware Store
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 935-937 NW Wall St.
gers_id: 339ff086-7774-4206-b8f5-18a0438df8c9
status: held
publishable: false
held_reason: HELD footprint 274m2/~38m diagonal vs 20x75ft nomination building, merged oversize
lon: -121.3140764
lat: 44.0595177
eave_height_m: 7.4
total_height_m: 7.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002980
quality:
  verdict: held
  held_reason: HELD footprint 274m2/~38m diagonal vs 20x75ft nomination building, merged oversize
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint merged/oversize
  gaps_count: null
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/84002980.py
model_file: models/oregon/deschutes/models-by-gers/339ff086-7774-4206-b8f5-18a0438df8c9.gltf
index: models/oregon/deschutes/index.yaml
---

# 84002980 — Smith, N. P., Pioneer Hardware Store

935-937 NW Wall St., Bend, Deschutes County, Oregon.

Status **held** — held: HELD footprint 274m2/~38m diagonal vs 20x75ft nomination building, merged oversize. GERS `339ff086-7774-4206-b8f5-18a0438df8c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002980.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint merged/oversize

## Gaps

- H
- E
- L
- D
- :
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
- 2
- 7
- 4
- m
- 2
-  
- d
- i
- a
- g
- o
- n
- a
- l
-  
- s
- t
- r
- i
- p
-  
- ~
- 3
- 8
- m
-  
- l
- o
- n
- g
-  
- v
- s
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
- 2
- 0
- x
- 7
- 5
- f
- t
-  
- (
- 1
- 3
- 9
- m
- 2
- )
- ;
-  
- m
- e
- r
- g
- e
- d
- /
- o
- v
- e
- r
- s
- i
- z
- e
- ,
-  
- m
- o
- d
- e
- l
- l
- e
- d
-  
- o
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
-  
- o
- n
- l
- y
-  
- f
- o
- r
-  
- r
- e
- v
- i
- e
- w
- .

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Smith, N. P., Pioneer Hardware Store (84002980) — tranche 8 sculptor review**

- Status: **held** — HELD footprint 274m2/~38m diagonal vs 20x75ft nomination building, merged oversize
- GERS: `339ff086-7774-4206-b8f5-18a0438df8c9`
- Script: `pipeline/manual/84002980.py`
- Packet: `models/oregon/by-gers/339ff086-7774-4206-b8f5-18a0438df8c9/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002980.pdf cache conflation/oregon/cache/84002980-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002980.pdf cache conflation/oregon/cache/84002980-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/84002980 

### Evidence read/viewed
Sec7+photos: 2-story wood-frame 20x75ft, lap siding, east storefront with awning + transoms, two 2nd front windows, enclosed 2nd-story south/west porch with ribbon multi-pane windows, wood cornice.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
HELD: footprint 274m2 diagonal strip ~38m long vs nomination 20x75ft (139m2); merged/oversize, modelled on footprint only for review.
- Footprint mismatch: footprint merged/oversize
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: HELD confirmed (274m2 diagonal footprint vs 20x75ft nomination, merged/oversize); cornice/awning posts added for the held record only.
- Iteration: fix applied in `pipeline/manual/84002980.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **held** — HELD footprint 274m2/~38m diagonal vs 20x75ft nomination building, merged oversize. Quality over count; no procedural generator used.
