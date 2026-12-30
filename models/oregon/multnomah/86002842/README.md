---
nrhp_ref: '86002842'
nrhp_refs_all:
- '86002842'
name: US National Bank Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 321 S.W. Sixth Ave.
gers_id: 0edf3292-0880-49e4-bb82-4f14ce55649f
status: finished
publishable: true
held_reason: null
lon: -122.67783684000001
lat: 45.521390600000004
eave_height_m: 19.2
total_height_m: 19.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002842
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
source_script: pipeline/manual/86002842.py
model_file: models/oregon/multnomah/models-by-gers/0edf3292-0880-49e4-bb82-4f14ce55649f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67783684000001
  lat: 45.521390600000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000be88b6636aab5ec0c946d6d0bcc24640acb827fe5eab5ec0ba4fe9bbb6c24640d5dbb0b75eab5ec0ccce47beb7c246408e46f4215eab5ec090b6966eb7c246400c8519645cab5ec09904b9d5bdc24640bf43f6e65cab5ec06fe12f1cbec246406b0080ad5cab5ec05db8bdeebec24640bcd28d0b62ab5ec07fcae7cbc1c24640dd065a2668ab5ec0fa69920ec5c24640be88b6636aab5ec0c946d6d0bcc24640
  bbox:
  - -122.6783685
  - 45.5212016
  - -122.6775141
  - 45.5216387
  index_anchor_offset_m: 8.75
---

# 86002842 — US National Bank Building

321 S.W. Sixth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0edf3292-0880-49e4-bb82-4f14ce55649f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002842.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- D
- i
- a
- g
- o
- n
- a
- l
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
- c
- o
- l
- u
- m
- n
- s
-  
- s
- q
- u
- a
- r
- e
- -
- s
- e
- c
- t
- i
- o
- n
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
- i
- o
- n
- s
- ,
-  
- o
- r
- n
- a
- m
- e
- n
- t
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

**US National Bank Building (86002842) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `0edf3292-0880-49e4-bb82-4f14ce55649f`
- Script: `pipeline/manual/86002842.py`
- Packet: `models/oregon/by-gers/0edf3292-0880-49e4-bb82-4f14ce55649f/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002842.pdf cache conflation/oregon/cache/86002842-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002842.pdf cache conflation/oregon/cache/86002842-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/86002842 

### Evidence read/viewed
Sec7+photos: steel reinforced concrete faced pinkish-gray glazed architectural terra cotta granite plinth, east Sixth Ave six free-standing colossal Corinthian columns 4 stories/54ft massive portico decorated entablature lion heads/palmettes/dentils/rinceau, five bays rusticated terra-cotta piers bronze window modules segmental pediments, central bronze doors eagle acroterion, south Stark 14 Corinthian pilasters 12 bays, elaborate parapet piers, enlarged 1925 matching Doyle design.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Diagonal footprint; columns square-section approximations, ornament simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: no roof/parapet cap (open colonnade shell); ear-clipped roof over 100x200ft parcel footprint and parapet band.
- Iteration: fix applied in `pipeline/manual/86002842.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
