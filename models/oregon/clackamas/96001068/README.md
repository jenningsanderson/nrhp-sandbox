---
nrhp_ref: '96001068'
nrhp_refs_all:
- '96001068'
name: Rogers, George, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 59 Wilbur St.
gers_id: a556f9d6-2901-47bd-a35c-1ced7757e655
status: finished
publishable: true
held_reason: null
lon: -122.66297184117647
lat: 45.41317202941177
eave_height_m: 5.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001068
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
source_script: pipeline/manual/96001068.py
model_file: models/oregon/clackamas/models-by-gers/a556f9d6-2901-47bd-a35c-1ced7757e655.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.66297184117647
  lat: 45.41317202941177
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000fe8579ea6caa5ec0d4731c89e1b44640ab178dc66baa5ec0334e4354e1b446407c4ed5986baa5ec0f110c64fe3b44640cebcc1bc6caa5ec026f67585e3b446405744a8ad6caa5ec0dfe75322e4b44640aa3f67776daa5ec0df156646e4b446406f9ae3816daa5ec09192c3cce3b446406eabb4206faa5ec079ac1919e4b44640b58828266faa5ec05c0938dfe3b4464085fe53bb70aa5ec01aa4e029e4b44640de46b9ea70aa5ec009e3022be2b44640d975148c6faa5ec06fc218ece1b446401a2087776faa5ec0801365cae2b44640915385506faa5ec0b09701c2e2b446402c465d6b6faa5ec04bec3598e1b446402d211ff46caa5ec039252026e1b44640fe8579ea6caa5ec0d4731c89e1b44640
  bbox:
  - -122.6631419
  - 45.413121
  - -122.6628172
  - 45.4132164
  index_anchor_offset_m: 3.21
---

# 96001068 — Rogers, George, House

59 Wilbur St., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `a556f9d6-2901-47bd-a35c-1ced7757e655`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- m
- e
- r
- g
- e
- s
-  
- h
- o
- u
- s
- e
- +
- g
- a
- r
- a
- g
- e
- +
- b
- r
- e
- e
- z
- e
- w
- a
- y
-  
- (
- a
- c
- c
- e
- p
- t
- e
- d
- ,
-  
- v
- o
- l
- u
- m
- e
- s
-  
- d
- i
- f
- f
- e
- r
- e
- n
- t
- i
- a
- t
- e
- d
- )
- ;
-  
- e
- x
- t
- e
- n
- d
- e
- d
-  
- e
- a
- s
- t
-  
- r
- o
- o
- f
-  
- s
- l
- o
- p
- e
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
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Rogers, George, House (96001068) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `a556f9d6-2901-47bd-a35c-1ced7757e655`
- Script: `pipeline/manual/96001068.py`
- Packet: `models/oregon/by-gers/a556f9d6-2901-47bd-a35c-1ced7757e655/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001068.pdf cache conflation/oregon/cache/96001068-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001068.pdf cache conflation/oregon/cache/96001068-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/96001068 

### Evidence read/viewed
Sec7+photos: stone ground/brick upper, clay tile; main 26x35ft 2-story front-gable ridge perpendicular to long axis; 20x26ft 1-story cross-gable east wing; west garage+breezeway; massive stone east chimney; chapel pointed-arch pair; south hood-gable entrance.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint merges house+garage+breezeway (accepted, volumes differentiated); extended east roof slope approximated.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: massive east stone chimney lacked cap/flue pots named in Sec.7; added stone cap and twin clay flue pots.
- Iteration: fix applied in `pipeline/manual/96001068.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
