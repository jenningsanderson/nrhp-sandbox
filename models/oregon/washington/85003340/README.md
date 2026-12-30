---
nrhp_ref: '85003340'
nrhp_refs_all:
- '85003340'
name: Schanen-Zolling House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 6750 S.W. Oleson Rd.
gers_id: e3d15f19-7dfe-42f5-bd44-0e52b0c37363
status: finished
publishable: true
held_reason: null
lon: -122.74913760000001
lat: 45.47083993846154
eave_height_m: 5.7
total_height_m: 8.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003340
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
source_script: pipeline/manual/85003340.py
model_file: models/oregon/washington/models-by-gers/e3d15f19-7dfe-42f5-bd44-0e52b0c37363.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.74913760000001
  lat: 45.47083993846154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000001ed14e17f3af5ec09046aa9443bc4640c0fffbf8f0af5ec0a2cb400a43bc4640de46b9eaf0af5ec0e316f37343bc464073092c25f0af5ec02baf4b4343bc46407fe5f7ecefaf5ec0bfc40e1945bc46401aa721aaf0af5ec04ead084845bc464073aa6ba3f0af5ec0654bfb8b45bc4640a2f721caf2af5ec053c6641646bc464084b064d8f2af5ec0e2f615b545bc4640fb3f87f9f2af5ec0473250be45bc4640ef63bb31f3af5ec096d5cff643bc464042340411f3af5ec05a1943ef43bc46401ed14e17f3af5ec09046aa9443bc4640
  bbox:
  - -122.7492184
  - 45.4707959
  - -122.7490189
  - 45.4708889
  index_anchor_offset_m: 1.49
---

# 85003340 — Schanen-Zolling House

6750 S.W. Oleson Rd., Portland, Washington County, Oregon.

Status **finished**. GERS `e3d15f19-7dfe-42f5-bd44-0e52b0c37363`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003340.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- G
- a
- m
- b
- r
- e
- l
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
- t
- a
- p
- e
- r
- e
- d
-  
- o
- f
- f
- s
- e
- t
-  
- +
-  
- g
- a
- b
- l
- e
-  
- c
- a
- p
- ;
-  
- d
- o
- r
- m
- e
- r
-  
- s
- w
- e
- e
- p
-  
- o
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
-  
- e
- d
- g
- e
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Schanen-Zolling House (85003340) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `e3d15f19-7dfe-42f5-bd44-0e52b0c37363`
- Script: `pipeline/manual/85003340.py`
- Packet: `models/oregon/by-gers/e3d15f19-7dfe-42f5-bd44-0e52b0c37363/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003340.pdf cache conflation/oregon/cache/85003340-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003340.pdf cache conflation/oregon/cache/85003340-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/85003340 

### Evidence read/viewed
Sec7+photos: Dutch Colonial 1.5-story gambrel, shed dormers sweeping full front/rear, lapped boards ground + shingle upper, 2-story gable east wing, 6ft-base tapered stone west chimney with hooded head, curved-pediment entry, shutters, 6/1 sash.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Gambrel approximated by tapered offset + gable cap; dormer sweep on footprint edges.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: full-front shed dormer read as a blank slab; added dormer volumes with sash windows sweeping the front slope.
- Iteration: fix applied in `pipeline/manual/85003340.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
