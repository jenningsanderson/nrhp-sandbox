---
nrhp_ref: '74001724'
nrhp_refs_all:
- '74001724'
name: Sweek, John, House
state: oregon
county: Washington
county_slug: washington
city: Tualatin
address: 18815 SW Boones Ferry Rd.
gers_id: bfacfd3a-1b1a-4a41-932e-110a5a5edab3
status: finished
publishable: true
held_reason: null
lon: -122.76494003636363
lat: 45.3842396
eave_height_m: 6.9
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001724.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001724.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001724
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
source_script: pipeline/manual/74001724.py
model_file: models/oregon/washington/models-by-gers/bfacfd3a-1b1a-4a41-932e-110a5a5edab3.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.76494003636363
  lat: 45.3842396
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000006ce1c336f3b05ec0ace5ce4c30b1464095607138f3b05ec0e7fd7f9c30b1464010fae307f8b05ec02f96d86b30b1464016ffd2fdf7b05ec07d0b46802eb146409acfb9dbf5b05ec09b8015962eb146403bb077daf5b05ec0dcb75a272eb1464059e3c7f3f4b05ec0ad33be2f2eb14640418af0e5f4b05ec08b4fa6762bb146403c8ed59cf2b05ec03d844c8d2bb14640194229b5f2b05ec02963d75130b146406ce1c336f3b05ec0ace5ce4c30b14640
  bbox:
  - -122.7651386
  - 45.3841389
  - -122.7648079
  - 45.384296
  index_anchor_offset_m: 8.01
---

# 74001724 — Sweek, John, House

18815 SW Boones Ferry Rd., Tualatin, Washington County, Oregon.

Status **finished**. GERS `bfacfd3a-1b1a-4a41-932e-110a5a5edab3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001724.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- i
- n
- c
- l
-  
- v
- e
- r
- a
- n
- d
- a
- h
- /
- w
- i
- n
- g
-  
- z
- o
- n
- e
- s
- ;
-  
- r
- o
- o
- f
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
-  
- m
- a
- i
- n
-  
- v
- s
-  
- w
- i
- n
- g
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
- w
- a
- l
- l
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Sweek, John, House (74001724) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `bfacfd3a-1b1a-4a41-932e-110a5a5edab3`
- Script: `pipeline/manual/74001724.py`
- Packet: `models/oregon/by-gers/bfacfd3a-1b1a-4a41-932e-110a5a5edab3/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001724.pdf cache conflation/oregon/cache/74001724-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001724.pdf cache conflation/oregon/cache/74001724-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/74001724 

### Evidence read/viewed
Sec7+photo: 2-story medium-steep gable main block pedimented north/south ends, balcony-roofed verandah east front + south end, 2-story piazza west under unbroken roof pitch, square columns, 6/6 sash irregular, two corbelled inside brick chimneys east slope at ridge, west wing similar detail + piazza + chimney.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint incl verandah/wing zones; roofs differentiated main vs wing over footprint walls.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: balcony-roofed verandah/piazza (the photo's defining feature) had slabs only; added square columns on both levels and the south end.
- Iteration: fix applied in `pipeline/manual/74001724.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
