---
nrhp_ref: '91001555'
nrhp_refs_all:
- '91001555'
name: Terminal Sales Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1220 SW. Morrison St.
gers_id: d2aaf450-9db8-47e8-a16b-04160d622c78
status: finished
publishable: true
held_reason: null
lon: -122.68470863529413
lat: 45.52044465882353
eave_height_m: 32.5
total_height_m: 42.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001555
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
source_script: pipeline/manual/91001555.py
model_file: models/oregon/multnomah/models-by-gers/d2aaf450-9db8-47e8-a16b-04160d622c78.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68470863529413
  lat: 45.52044465882353
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000e9dca3edceab5ec000998c1997c24640867c2b6dccab5ec05bab8779a0c24640411c3570d1ab5ec00c1c7519a3c24640bec11726d3ab5ec059294effa3c24640ff23d3a1d3ab5ec01dc9e53fa4c246409411bcc6d3ab5ec09a8ea5b4a3c24640d5a18966d4ab5ec07e39b35da1c246405e6e8b8dd4ab5ec0e9c193cca0c24640b1cba612d4ab5ec02522fc8ba0c246400a592778d4ab5ec0c61ffb0f9fc24640ec9ba0f2d4ab5ec0c1c41f459dc2464070f6bd3cd3ab5ec074b7465f9cc246401239d8f6d1ab5ec0da0c26b49bc24640dc7e9eabd2ab5ec0ac1e300f99c2464082a966d6d2ab5ec035eecd6f98c2464090076c18cfab5ec089682a7a96c24640e9dca3edceab5ec000998c1997c24640
  bbox:
  - -122.6848723
  - 45.5202172
  - -122.6843522
  - 45.5206375
  index_anchor_offset_m: 6.67
---

# 91001555 — Terminal Sales Building

1220 SW. Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d2aaf450-9db8-47e8-a16b-04160d622c78`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001555.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- r
- r
- e
- g
- u
- l
- a
- r
-  
- i
- n
- c
- l
-  
- l
- o
- w
-  
- b
- l
- o
- c
- k
- /
- a
- r
- c
- a
- d
- e
- ;
-  
- u
- p
- p
- e
- r
-  
- s
- l
- a
- b
- /
- t
- o
- w
- e
- r
-  
- i
- n
- s
- e
- t
-  
- w
- i
- t
- h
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
- ,
-  
- u
- n
- b
- u
- i
- l
- t
-  
- w
- e
- s
- t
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
- m
- o
- d
- e
- l
- l
- e
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Terminal Sales Building (91001555) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `d2aaf450-9db8-47e8-a16b-04160d622c78`
- Script: `pipeline/manual/91001555.py`
- Packet: `models/oregon/by-gers/d2aaf450-9db8-47e8-a16b-04160d622c78/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001555.pdf cache conflation/oregon/cache/91001555-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001555.pdf cache conflation/oregon/cache/91001555-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/91001555 

### Evidence read/viewed
Sec7+photos: 12/13-story reinforced concrete Neo-Gothic Art Deco, setbacks, projecting piers to roofline, vertical emphasis window strips, 23ft round-headed travertine/terra-cotta entry arch, display/office floors plate glass arcade, low block + taller central tower massing, two brown terraconin shades.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint irregular incl low block/arcade; upper slab/tower inset within footprint, unbuilt west wing not modelled.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: 23ft round-headed entry arch and setback parapet were indistinct; added proud entry arch and setback band.
- Iteration: fix applied in `pipeline/manual/91001555.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
