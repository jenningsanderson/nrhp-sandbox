---
nrhp_ref: '74001714'
nrhp_refs_all:
- '74001714'
name: U.S. Customhouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 220 NW 8th Ave.
gers_id: 06d73dc0-ddfe-4493-8ada-28931e081a00
status: finished
publishable: true
held_reason: null
lon: -122.6780933888889
lat: 45.524833962962965
eave_height_m: 13.2
total_height_m: 19.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001714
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
source_script: pipeline/manual/74001714.py
model_file: models/oregon/multnomah/models-by-gers/06d73dc0-ddfe-4493-8ada-28931e081a00.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6780933888889
  lat: 45.524833962962965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001b000000adb36b8c67ab5ec0f7425c9434c3464070bac0406bab5ec04a13a57334c34640cfc2f92f6bab5ec017b02eb830c34640acec16dc6aab5ec0d5eeb2ba30c34640425c397b67ab5ec0c3dfe5d830c3464018dd8b7967ab5ec05815866d30c34640ad29352067ab5ec0ac13e17030c3464048d7f10467ab5ec0f64d50792ac34640e92add5d67ab5ec0380fcc762ac34640bfab2f5c67ab5ec0b5029e0f2ac3464064e190b26aab5ec0c7116bf129c346403ad5100b6bab5ec0731310ee29c34640cf7ddef96aab5ec099b3e32b26c346405454fd4a67ab5ec0dba2714d26c346400d77894567ab5ec04c78f82125c3464074c1cf6e63ab5ec023275d4425c34640bb9e437463ab5ec0e0d5726726c346406a0eb5125fab5ec03402e08e26c34640a0c552245fab5ec0555689682ac34640b15bba3860ab5ec05b5b785e2ac346409f4ced5660ab5ec03a58ffe730c346406a53d0485fab5ec0a09339f130c346406a6ad95a5fab5ec01b193fe834c346404a9e46b563ab5ec05caca8c134c34640917bbaba63ab5ec01456cfee35c34640f590df9167ab5ec0a9e793cb35c34640adb36b8c67ab5ec0f7425c9434c34640
  bbox:
  - -122.6784212
  - 45.5245707
  - -122.6776778
  - 45.5250834
  index_anchor_offset_m: 10.56
---

# 74001714 — U.S. Customhouse

220 NW 8th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `06d73dc0-ddfe-4493-8ada-28931e081a00`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001714.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- H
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
- k
- e
- p
- t
- ;
-  
- t
- o
- w
- e
- r
-  
- b
- l
- o
- c
- k
- s
-  
- i
- n
- s
- e
- t
- ,
-  
- l
- o
- g
- g
- i
- a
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

**U.S. Customhouse (74001714) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `06d73dc0-ddfe-4493-8ada-28931e081a00`
- Script: `pipeline/manual/74001714.py`
- Packet: `models/oregon/by-gers/06d73dc0-ddfe-4493-8ada-28931e081a00/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001714.pdf cache conflation/oregon/cache/74001714-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001714.pdf cache conflation/oregon/cache/74001714-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/74001714 

### Evidence read/viewed
Sec7+photos: H-shaped plan 3-story with 4-story blocks pyramidal roofs center north/south wings, west loggia formal entry 8th Ave, rusticated granite ground round-arched openings radiating voussoirs, buff pressed brick 2nd/3rd quoining, molded terra-cotta window panels flat/pedimented arch heads hooded 2nd lintels, classical entablature + attic screening shallow hipped roof.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
H footprint kept; tower blocks inset, loggia columns simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: west loggia columns stopped at the ground storey and entablature was weak; extended loggia columns and added entablature/attic band.
- Iteration: fix applied in `pipeline/manual/74001714.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
