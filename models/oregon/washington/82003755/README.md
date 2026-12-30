---
nrhp_ref: '82003755'
nrhp_refs_all:
- '82003755'
name: Sholes, Albert S., House
state: oregon
county: Washington
county_slug: washington
city: Cornelius
address: 1599 S. Alpine St.
gers_id: a40b730b-1989-4531-81b5-1fb10d439bb8
status: finished
publishable: true
held_reason: null
lon: -123.05226774
lat: 45.5189981
eave_height_m: 6.7
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003755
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
source_script: pipeline/manual/82003755.py
model_file: models/oregon/washington/models-by-gers/a40b730b-1989-4531-81b5-1fb10d439bb8.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -123.05226774
  lat: 45.5189981
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000056a5e32057c35ec098bd6c3b6dc2464021054f2157c35ec0c05ebc7a70c24640babda4315ac35ec02c9fe57970c24640f05d39315ac35ec004fe953a6dc2464056a5e32057c35ec098bd6c3b6dc24640
  bbox:
  - -123.05238
  - 45.5189584
  - -123.0521929
  - 45.5190576
  index_anchor_offset_m: 1.82
---

# 82003755 — Sholes, Albert S., House

1599 S. Alpine St., Cornelius, Washington County, Oregon.

Status **finished**. GERS `a40b730b-1989-4531-81b5-1fb10d439bb8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003755.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- W
-  
- m
- a
- i
- d
- /
- s
- u
- n
- r
- o
- o
- m
-  
- w
- i
- n
- g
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
- r
- e
- c
- t
- a
- n
- g
- u
- l
- a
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
- ;
-  
- p
- e
- r
- g
- o
- l
- a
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

**Sholes, Albert S., House (82003755) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `a40b730b-1989-4531-81b5-1fb10d439bb8`
- Script: `pipeline/manual/82003755.py`
- Packet: `models/oregon/by-gers/a40b730b-1989-4531-81b5-1fb10d439bb8/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003755.pdf cache conflation/oregon/cache/82003755-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003755.pdf cache conflation/oregon/cache/82003755-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/82003755 

### Evidence read/viewed
Sec7+photos: 2.5-story Craftsman/Georgian, gable roof with shingle-clad eaveless ends + bold outrigger eave, strict symmetrical north facade, segmental-arched pedimented portico, 3 stairhall casements, central 2-bay shed dormer, clinker chimneys (east outside + west inside), east pergola.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
SW maid/sunroom wing not distinct in rectangular footprint; pergola simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: segmental-arch pedimented portico was a thin slab; added portico columns and pediment gable on the symmetrical north facade.
- Iteration: fix applied in `pipeline/manual/82003755.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
