---
nrhp_ref: '93001499'
nrhp_refs_all:
- '93001499'
name: Gotter Hotel
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 301 W. Main St.
gers_id: 83ccb336-2463-4f1d-93f2-2da6a44c88a6
status: finished
publishable: true
held_reason: null
lon: -117.28044554
lat: 45.425722719999996
eave_height_m: 11.2
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001499.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001499.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001499
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 18.8x16.5m/313m2 vs 60x110ft lot; building depth approx, frontages correct
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001499.py
model_file: models/oregon/wallowa/models-by-gers/83ccb336-2463-4f1d-93f2-2da6a44c88a6.gltf
index: models/oregon/wallowa/index.yaml
anchor:
  lon: -117.28044554
  lat: 45.425722719999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000083aa2c65f4515dc0309ba50980b64640b94ac164f4515dc02c4c3a257bb64640af21dd74f0515dc0c10b11267bb6464079814875f0515dc0c45a7c0a80b6464083aa2c65f4515dc0309ba50980b64640
  bbox:
  - -117.2805417
  - 45.4256331
  - -117.2803013
  - 45.4257825
  index_anchor_offset_m: 2.5
---

# 93001499 — Gotter Hotel

301 W. Main St., Enterprise, Wallowa County, Oregon.

Status **finished**. GERS `83ccb336-2463-4f1d-93f2-2da6a44c88a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001499.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 18.8x16.5m/313m2 vs 60x110ft lot; building depth approx, frontages correct

## Gaps

- 1-story kitchen addition on alley (N) inside footprint, not separate mass

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001499 Gotter Hotel (Enterprise) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/93001499.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/83ccb336-2463-4f1d-93f2-2da6a44c88a6/` (metadata.json + model.gltf, 1016 tris, 151674 bytes).
Status: **publishable**

View compared: SE corner vs south/east photo.

### Iteration 1 -> 2
Render1 fan roof; iter2 slab roof inside parapet. Corner door/pediment, white bands, awning retained. Kitchen addition inside footprint.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: 3-story red brick, white string courses/parapet, beveled corner entrance bay w/ pediment, 3 storefront bays/facade, flat-arch windows
- Photos viewed: SE corner composition, white bands, awning, painted storefront piers
- Gap: 1-story kitchen addition on alley (N) inside footprint, not separate mass
- Footprint: Footprint 18.8x16.5m/313m2 vs 60x110ft lot; building depth approx, frontages correct

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/93001499.py`, reran with argument `3`.
Status: **publishable**
Packet after iter3: `models/oregon/by-gers/83ccb336-2463-4f1d-93f2-2da6a44c88a6/` (1124 tris, 167228 bytes, metadata iterations=3).
Fixes: Footprint flat roof replacing inset slab trench; beveled corner bay + pediment pulled flush to chamfer; E awning added; white storefront piers both facades (photo 1).
Remaining: 1-story kitchen addition on alley inside footprint, not separate mass; corner bay still panel massing, not true chamfer cut in footprint.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
