---
nrhp_ref: '85001178'
nrhp_refs_all:
- '85001178'
name: Stevens, Charles, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1388 Franklin Ave.
gers_id: 50177a8f-61dc-4b04-92e9-5fcafb772d3f
status: finished
publishable: true
held_reason: null
lon: -123.82870074285714
lat: 46.187163271428574
eave_height_m: 6.7
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001178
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
source_script: pipeline/manual/85001178.py
model_file: models/oregon/clatsop/models-by-gers/50177a8f-61dc-4b04-92e9-5fcafb772d3f.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82870074285714
  lat: 46.187163271428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000090c9987109f55ec06ad55350f6174740d128b8b30af55ec0e11f5b3bf61747405a9995920af55ec066c86768f21747405b8b602d08f55ec0b9f4d48ff2174740975ef64608f55ec0d0fc2081f5174740540d0c6a09f55ec071c6d56df517474090c9987109f55ec06ad55350f6174740
  bbox:
  - -123.8287782
  - 46.1870852
  - -123.8286241
  - 46.1872044
  index_anchor_offset_m: 3.28
---

# 85001178 — Stevens, Charles, House

1388 Franklin Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `50177a8f-61dc-4b04-92e9-5fcafb772d3f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001178.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- u
- d
- e
- s
-  
- a
- d
- d
- i
- t
- i
- o
- n
- s
- ;
-  
- e
- n
- c
- l
- o
- s
- e
- d
-  
- p
- o
- r
- c
- h
-  
- g
- l
- a
- z
- i
- n
- g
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
-  
- t
- o
-  
- p
- o
- r
- c
- h
- +
- b
- a
- l
- c
- o
- n
- y
-  
- r
- a
- i
- l
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Stevens, Charles, House (85001178) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `50177a8f-61dc-4b04-92e9-5fcafb772d3f`
- Script: `pipeline/manual/85001178.py`
- Packet: `models/oregon/by-gers/50177a8f-61dc-4b04-92e9-5fcafb772d3f/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001178.pdf cache conflation/oregon/cache/85001178-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001178.pdf cache conflation/oregon/cache/85001178-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/85001178 

### Evidence read/viewed
Sec7+photos: Italianate 2-story narrow clapboard gray/white trim, shallow hipped green composition roof bracketed eaves, main 24x32ft enlarged west 1885 + north 1942, south front porch enclosed with second-hand sashes on stone piers, balcony above, 2/2 sash asymmetrical front.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint includes additions; enclosed porch glazing simplified to porch+balcony rail.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: south enclosed porch + balcony above read as a slab; added posts, balcony rail and proud porch glazing.
- Iteration: fix applied in `pipeline/manual/85001178.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
