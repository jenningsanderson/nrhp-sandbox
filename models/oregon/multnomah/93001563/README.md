---
nrhp_ref: '93001563'
nrhp_refs_all:
- '93001563'
name: Salerno Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2325 NE. Flanders St.
gers_id: 62ae5b4a-1ca9-414b-9796-a596ca0a1990
status: finished
publishable: true
held_reason: null
lon: -122.64182671176471
lat: 45.525931552941174
eave_height_m: 7.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001563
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
source_script: pipeline/manual/93001563.py
model_file: models/oregon/multnomah/models-by-gers/62ae5b4a-1ca9-414b-9796-a596ca0a1990.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64182671176471
  lat: 45.525931552941174
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001100000025c0fa8914a95ec09740a5a54dc34640c6a0b88814a95ec0bf85d09c50c3464018c4510317a95ec0e9047e9e50c34640ee44a40117a95ec070383d3954c346407f390e1714a95ec0b1f9b83654c346404999791714a95ec07cb8e4b853c346408b2f7f2a13a95ec0523937b753c34640c1cf132a13a95ec0b1f9b83654c34640e683544010a95ec05efb5d3354c346400f03024210a95ec0d7c79e9850c3464091c140c612a95ec09506239b50c34640bb40eec712a95ec06dc1f7a34dc3464087c66efa0ea95ec01ac39ca04dc34640d5a8d1f50ea95ec0b0bf362c57c346402383dc4518a95ec0803b9a3457c34640d6a0794a18a95ec07ffed6a94dc3464025c0fa8914a95ec09740a5a54dc34640
  bbox:
  - -122.6421076
  - 45.5258065
  - -122.6415381
  - 45.5260988
  index_anchor_offset_m: 19.46
---

# 93001563 — Salerno Apartments

2325 NE. Flanders St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `62ae5b4a-1ca9-414b-9796-a596ca0a1990`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001563.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- t
- r
- a
- c
- e
- s
-  
- o
- u
- t
- e
- r
- +
- i
- n
- n
- e
- r
-  
- c
- o
- u
- r
- t
- y
- a
- r
- d
-  
- r
- i
- n
- g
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
- )
- ;
-  
- w
- i
- n
- g
-  
- r
- o
- o
- f
- s
-  
- s
- e
- g
- m
- e
- n
- t
- e
- d
-  
- t
- o
-  
- k
- e
- e
- p
-  
- c
- o
- u
- r
- t
-  
- o
- p
- e
- n
- ;
-  
- b
- a
- l
- c
- o
- n
- i
- e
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
-  
- t
- o
-  
- b
- a
- n
- d
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Salerno Apartments (93001563) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `62ae5b4a-1ca9-414b-9796-a596ca0a1990`
- Script: `pipeline/manual/93001563.py`
- Packet: `models/oregon/by-gers/62ae5b4a-1ca9-414b-9796-a596ca0a1990/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001563.pdf cache conflation/oregon/cache/93001563-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001563.pdf cache conflation/oregon/cache/93001563-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/93001563 

### Evidence read/viewed
Sec7+photos: stucco Italian courtyard apts, 18 two-story townhouses round enclosed court, tile roofs, projecting corner towers/porches with battlement projections, 3-story central north bell tower with louvered arched attic + court arch, arched openings, iron balconies, basement garages.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint traces outer+inner courtyard ring (accepted); wing roofs segmented to keep court open; balconies simplified to bands.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: 3-storey north bell tower was barely above wing roofs; raised tower with louvered arched attic openings and tile hip cap, courtyard kept open.
- Iteration: fix applied in `pipeline/manual/93001563.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
