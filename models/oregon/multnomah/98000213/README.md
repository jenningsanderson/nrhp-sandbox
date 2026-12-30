---
nrhp_ref: '98000213'
nrhp_refs_all:
- '98000213'
name: Stevens Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 812 SW. Washington St.
gers_id: a5e166bd-2b3c-4b17-b273-f53f72f3526b
status: finished
publishable: true
held_reason: null
lon: -122.6803337
lat: 45.52087956666667
eave_height_m: 45.6
total_height_m: 45.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000213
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
source_script: pipeline/manual/98000213.py
model_file: models/oregon/multnomah/models-by-gers/a5e166bd-2b3c-4b17-b273-f53f72f3526b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6803337
  lat: 45.52087956666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000a15c644c8bab5ec0a63fa0d8afc246401dd198a48dab5ec03f092241a7c24640891d328a8aab5ec0e7ddfd96a5c246404349923188ab5ec04e147c2eaec24640a2db018d88ab5ec0067c235faec24640a15c644c8bab5ec0a63fa0d8afc24640
  bbox:
  - -122.6805202
  - 45.5206784
  - -122.6801876
  - 45.5209914
  index_anchor_offset_m: 5.18
---

# 98000213 — Stevens Building

812 SW. Washington St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a5e166bd-2b3c-4b17-b273-f53f72f3526b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000213.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 1
- 9
- 5
- 4
-  
- b
- a
- s
- e
-  
- r
- e
- m
- o
- d
- e
- l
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
- ;
-  
- f
- i
- r
- e
-  
- e
- s
- c
- a
- p
- e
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

**Stevens Building (98000213) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `a5e166bd-2b3c-4b17-b273-f53f72f3526b`
- Script: `pipeline/manual/98000213.py`
- Packet: `models/oregon/by-gers/a5e166bd-2b3c-4b17-b273-f53f72f3526b/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000213.pdf cache conflation/oregon/cache/98000213-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000213.pdf cache conflation/oregon/cache/98000213-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/98000213 

### Evidence read/viewed
Sec7+photos: 12-story, retail base storefronts, rusticated superposed 2nd with Chicago windows, 8-story grey-tan brick shaft paired double-hung windows in bays, belt course + off-white terra-cotta top 2 stories with pilasters/decorated spandrels, bold modillioned entablature cornice.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
1954 base remodel simplified; fire escape not modelled.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: bold modillioned entablature/roof were fan-open; ear-clipped roof and strengthened entablature band (50x100ft lot, footprint 491m2 close).
- Iteration: fix applied in `pipeline/manual/98000213.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
