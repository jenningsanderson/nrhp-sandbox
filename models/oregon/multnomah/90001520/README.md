---
nrhp_ref: '90001520'
nrhp_refs_all:
- '90001520'
name: Strong, Alice Henderson, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2241 SW Montgomery Dr.
gers_id: 517ed229-9597-4fd1-8581-1c23656a6bba
status: finished
publishable: true
held_reason: null
lon: -122.70098556666667
lat: 45.51188398666667
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001520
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
source_script: pipeline/manual/90001520.py
model_file: models/oregon/multnomah/models-by-gers/517ed229-9597-4fd1-8581-1c23656a6bba.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70098556666667
  lat: 45.51188398666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000665ded72dbac5ec0fdfe284586c1464013036e27dbac5ec09761928087c146408a1cc7b4dbac5ec043bf5bc587c146407ee4d6a4dbac5ec031dea00788c146401e914a0cddac5ec01f871cb688c14640ca4a3899ddac5ec09d24027a86c1464035b973bcddac5ec0149d1b8986c146405fab4e18deac5ec021db430c85c14640d0ab4bd7ddac5ec033ea10ee84c146409a95ed43deac5ec05e41e43e83c14640d04c8b55deac5ec099fd704683c14640883e69f2deac5ec0297c11c880c1464047551344ddac5ec0b9228cfa7fc14640e31f11aedbac5ec080af326486c14640665ded72dbac5ec0fdfe284586c14640
  bbox:
  - -122.7011076
  - 45.5117181
  - -122.7008761
  - 45.5119846
  index_anchor_offset_m: 4.53
---

# 90001520 — Strong, Alice Henderson, House

2241 SW Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `517ed229-9597-4fd1-8581-1c23656a6bba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001520.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- l
- o
- n
- g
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
- i
- n
- c
- l
-  
- g
- a
- r
- a
- g
- e
-  
- b
- a
- y
- ;
-  
- e
- y
- e
- b
- r
- o
- w
-  
- c
- u
- r
- v
- e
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
- h
- i
- p
-  
- d
- o
- r
- m
- e
- r
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Strong, Alice Henderson, House (90001520) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `517ed229-9597-4fd1-8581-1c23656a6bba`
- Script: `pipeline/manual/90001520.py`
- Packet: `models/oregon/by-gers/517ed229-9597-4fd1-8581-1c23656a6bba/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001520.pdf cache conflation/oregon/cache/90001520-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001520.pdf cache conflation/oregon/cache/90001520-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/90001520 

### Evidence read/viewed
Sec7+photos: Arts&Crafts English Cottage wood shingle, complex hipped-gable roof 3 bays each own hipped gable (living north, service center, garage south projecting east), intersecting hip north bay, eyebrow arch entry/dormers, shed dormers, multi-pane sash/casements irregular, stucco north chimney, flared 1st floor rear.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint long diagonal incl garage bay; eyebrow curves approximated hip dormers.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: garage bay door and eyebrow dormer were indistinct in the long diagonal footprint; added garage door panel and front dormer.
- Iteration: fix applied in `pipeline/manual/90001520.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
