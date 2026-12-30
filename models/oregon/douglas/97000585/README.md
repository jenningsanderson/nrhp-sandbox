---
nrhp_ref: '97000585'
nrhp_refs_all:
- '97000585'
name: Smith, Henry Clay, House
state: oregon
county: Douglas
county_slug: douglas
city: Winston
address: 275 Winston Section Rd.
gers_id: 8360ea86-b892-44e8-b6fe-ac4a790a4ab8
status: finished
publishable: true
held_reason: null
lon: -123.3981910909091
lat: 43.13138698181818
eave_height_m: 4.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000585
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
source_script: pipeline/manual/97000585.py
model_file: models/oregon/douglas/models-by-gers/8360ea86-b892-44e8-b6fe-ac4a790a4ab8.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.3981910909091
  lat: 43.13138698181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000fba7c06e7dd95ec060668e9bd09045406d1e87c17cd95ec0ad5ffaa8d09045407f445db57cd95ec0ae934440cf90454009a7052f7ad95ec0d13b1570cf9045408c40063c7ad95ec0dd3fbbe8d090454057d11f9a79d95ec000ba79f4d0904540682508b279d95ec0bd6257a4d390454096f9580b7dd95ec023426d65d3904540fc1d8a027dd95ec02905dd5ed29045407220da7d7dd95ec059897956d2904540fba7c06e7dd95ec060668e9bd0904540
  bbox:
  - -123.3982844
  - 43.1313248
  - -123.398047
  - 43.1314588
  index_anchor_offset_m: 2.39
---

# 97000585 — Smith, Henry Clay, House

275 Winston Section Rd., Winston, Douglas County, Oregon.

Status **finished**. GERS `8360ea86-b892-44e8-b6fe-ac4a790a4ab8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000585.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- e
- l
- l
- /
- l
- e
- a
- n
- -
- t
- o
- s
- ;
-  
- j
- e
- r
- k
- i
- n
-  
- h
- e
- a
- d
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
- b
- y
-  
- h
- i
- p
-  
- e
- n
- d
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Smith, Henry Clay, House (97000585) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `8360ea86-b892-44e8-b6fe-ac4a790a4ab8`
- Script: `pipeline/manual/97000585.py`
- Packet: `models/oregon/by-gers/8360ea86-b892-44e8-b6fe-ac4a790a4ab8/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000585.pdf cache conflation/oregon/cache/97000585-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000585.pdf cache conflation/oregon/cache/97000585-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/97000585 

### Evidence read/viewed
Sec7+photos: 1.5-story stucco 40x44ft, side-gabled main + south ell lean-tos, jerkin-head gable roofs, long continuous shed dormers front/rear with paired sash, central north pedimented portico, gable-end verandas with balustraded decks, west outside brick chimney.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint includes ell/lean-tos; jerkin heads approximated by hip ends.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: gable-end verandas lacked balustraded decks and portico lacked columns; added deck rails and portico posts.
- Iteration: fix applied in `pipeline/manual/97000585.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
