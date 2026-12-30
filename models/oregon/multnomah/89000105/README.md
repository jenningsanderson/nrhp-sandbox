---
nrhp_ref: '89000105'
nrhp_refs_all:
- '89000105'
name: Santa Barbara Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2052 SE Hawthorne
gers_id: 0f4abec9-f067-4b39-a93c-1d5d6ded02f8
status: finished
publishable: true
held_reason: null
lon: -122.6444468875
lat: 45.5118700125
eave_height_m: 9.7
total_height_m: 13.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000105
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
source_script: pipeline/manual/89000105.py
model_file: models/oregon/multnomah/models-by-gers/0f4abec9-f067-4b39-a93c-1d5d6ded02f8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6444468875
  lat: 45.5118700125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000006f826f9a3ea95ec0fe0461b884c146405180cdde3ea95ec0a48b4d2b85c14640f2608bdd3ea95ec0e454c61a89c14640aff25f7b41a95ec00dd4731c89c146406d31e47d41a95ec029d8351081c14640f92ccf833ba95ec0d6d9da0c81c14640656df8823ba95ec0d485b3b684c146406f826f9a3ea95ec0fe0461b884c14640
  bbox:
  - -122.6446223
  - 45.5117508
  - -122.6442573
  - 45.5119968
  index_anchor_offset_m: 7.12
---

# 89000105 — Santa Barbara Apartments

2052 SE Hawthorne, Portland, Multnomah County, Oregon.

Status **finished**. GERS `0f4abec9-f067-4b39-a93c-1d5d6ded02f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000105.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- L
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
- a
- c
- c
- e
- p
- t
- e
- d
- ;
-  
- t
- o
- w
- e
- r
-  
- q
- u
- o
- i
- n
- s
- /
- m
- e
- d
- a
- l
- l
- i
- o
- n
- s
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

**Santa Barbara Apartments (89000105) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `0f4abec9-f067-4b39-a93c-1d5d6ded02f8`
- Script: `pipeline/manual/89000105.py`
- Packet: `models/oregon/by-gers/0f4abec9-f067-4b39-a93c-1d5d6ded02f8/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000105.pdf cache conflation/oregon/cache/89000105-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000105.pdf cache conflation/oregon/cache/89000105-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/89000105 

### Evidence read/viewed
Sec7+photos: 3-story red brick Spanish Colonial, flat roof half-parapet with cast-stone piers/finials + Spanish tile hoods, square corner towers rising 1 story above roof with twin half-round arches + quoins, diagonal entrance at wing intersection with cast-concrete facade/pediment.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
L footprint accepted; tower quoins/medallions simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: square corner towers rising a storey above roof with twin half-round arches were too small; rebuilt/raised both towers with arched openings and caps.
- Iteration: fix applied in `pipeline/manual/89000105.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
